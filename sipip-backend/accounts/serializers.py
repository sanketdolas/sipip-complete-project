"""
Accounts Serializers
Request/Response validation and transformation
"""
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from .models import User, Employee, Stakeholder


class UserSerializer(serializers.ModelSerializer):
    """User read/write serializer"""
    full_name = serializers.ReadOnlyField()
    role_display = serializers.CharField(source='get_role_display', read_only=True)
    
    class Meta:
        model = User
        fields = ['id', 'email', 'first_name', 'last_name', 'full_name', 'role', 
                  'role_display', 'avatar', 'bio', 'phone', 'is_active', 
                  'is_verified', 'date_joined', 'last_login']
        read_only_fields = ['id', 'date_joined', 'last_login']
    
    def update(self, instance, validated_data):
        instance.first_name = validated_data.get('first_name', instance.first_name)
        instance.last_name = validated_data.get('last_name', instance.last_name)
        instance.bio = validated_data.get('bio', instance.bio)
        instance.phone = validated_data.get('phone', instance.phone)
        if 'avatar' in validated_data:
            instance.avatar = validated_data['avatar']
        instance.save()
        return instance


class RegisterSerializer(serializers.ModelSerializer):
    """Registration serializer with password validation"""
    password = serializers.CharField(write_only=True, validators=[validate_password], min_length=8)
    password2 = serializers.CharField(write_only=True, min_length=8)
    role = serializers.ChoiceField(choices=[('employee', 'Employee'), ('stakeholder', 'Stakeholder')])
    
    class Meta:
        model = User
        fields = ['email', 'first_name', 'last_name', 'role', 'password', 'password2']
    
    def validate(self, data):
        if data['password'] != data.pop('password2'):
            raise serializers.ValidationError({'password': 'Passwords must match.'})
        if User.objects.filter(email=data['email'].lower()).exists():
            raise serializers.ValidationError({'email': 'Email already registered.'})
        return data
    
    def create(self, validated_data):
        with transaction.atomic():
            user = User.objects.create_user(
                email=validated_data['email'].lower(),
                first_name=validated_data['first_name'],
                last_name=validated_data['last_name'],
                role=validated_data['role'],
                password=validated_data['password'],
                is_active=True,
            )
            return user


class ChangePasswordSerializer(serializers.Serializer):
    """Change password serializer"""
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True, validators=[validate_password], min_length=8)
    confirm_password = serializers.CharField(write_only=True, min_length=8)
    
    def validate(self, data):
        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError({'new_password': 'Passwords must match.'})
        return data


class EmployeeSerializer(serializers.ModelSerializer):
    """Employee serializer with nested user"""
    user = UserSerializer(read_only=True)
    full_name = serializers.ReadOnlyField()
    email = serializers.ReadOnlyField()
    is_manager = serializers.SerializerMethodField()
    
    class Meta:
        model = Employee
        fields = ['id', 'user', 'full_name', 'email', 'employee_id', 'department', 
                  'designation', 'phone', 'address', 'join_date', 'end_date', 
                  'salary', 'manager', 'total_projects', 'total_tasks_completed', 
                  'current_kpi_score', 'is_manager', 'created_at', 'updated_at']
        read_only_fields = ['id', 'total_projects', 'total_tasks_completed', 'created_at', 'updated_at']
    
    def get_is_manager(self, obj):
        return obj.is_manager()


class EmployeeListSerializer(serializers.ModelSerializer):
    """Lightweight employee serializer for list views"""
    full_name = serializers.CharField(source='user.full_name')
    email = serializers.CharField(source='user.email')
    
    class Meta:
        model = Employee
        fields = ['id', 'employee_id', 'full_name', 'email', 'department', 
                  'designation', 'current_kpi_score']


class StakeholderSerializer(serializers.ModelSerializer):
    """Stakeholder serializer with nested user"""
    user = UserSerializer(read_only=True)
    email = serializers.ReadOnlyField(source='user.email')
    
    class Meta:
        model = Stakeholder
        fields = ['id', 'user', 'email', 'company_name', 'industry', 'website', 
                  'contact_name', 'contact_email', 'phone', 'address', 
                  'contract_value', 'contract_start_date', 'contract_end_date', 
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class StakeholderListSerializer(serializers.ModelSerializer):
    """Lightweight stakeholder serializer for list views"""
    contact_person = serializers.CharField(source='user.full_name')
    email = serializers.CharField(source='user.email')
    
    class Meta:
        model = Stakeholder
        fields = ['id', 'company_name', 'contact_person', 'email', 'industry', 'phone']


class UserDetailSerializer(serializers.ModelSerializer):
    """Detailed user serializer with related objects"""
    role_display = serializers.CharField(source='get_role_display', read_only=True)
    employee = EmployeeSerializer(read_only=True)
    stakeholder = StakeholderSerializer(read_only=True)
    
    class Meta:
        model = User
        fields = ['id', 'email', 'first_name', 'last_name', 'role', 'role_display',
                  'avatar', 'bio', 'phone', 'is_active', 'is_verified', 
                  'date_joined', 'last_login', 'employee', 'stakeholder']
        read_only_fields = ['id', 'date_joined', 'last_login']


class ForgotPasswordSerializer(serializers.Serializer):
    """Forgot password request serializer"""
    email = serializers.EmailField()
    
    def validate_email(self, value):
        if not User.objects.filter(email=value).exists():
            raise serializers.ValidationError('No user found with this email.')
        return value


class ResetPasswordSerializer(serializers.Serializer):
    """Reset password with token"""
    token = serializers.CharField()
    new_password = serializers.CharField(write_only=True, validators=[validate_password], min_length=8)
    confirm_password = serializers.CharField(write_only=True, min_length=8)
    
    def validate(self, data):
        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError({'new_password': 'Passwords must match.'})
        return data
