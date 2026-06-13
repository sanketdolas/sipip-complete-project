"""
Projects Serializers
"""
from rest_framework import serializers
from .models import Project, ProjectMember, Task, KPIMetric, Attendance, Feedback, Milestone


class ProjectMemberSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source='employee.full_name', read_only=True)
    employee_email = serializers.CharField(source='employee.user.email', read_only=True)
    
    class Meta:
        model = ProjectMember
        fields = ['id', 'employee', 'employee_name', 'employee_email', 'role', 'joined_at']


class ProjectSerializer(serializers.ModelSerializer):
    manager_name = serializers.CharField(source='manager.full_name', read_only=True)
    client_name = serializers.CharField(source='client.company_name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    priority_display = serializers.CharField(source='get_priority_display', read_only=True)
    task_count = serializers.SerializerMethodField()
    completed_task_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'client', 'client_name', 'manager', 
                  'manager_name', 'status', 'status_display', 'priority', 'priority_display',
                  'budget', 'spent', 'start_date', 'deadline', 'progress', 
                  'task_count', 'completed_task_count', 'created_at', 'updated_at']
        read_only_fields = ['id', 'progress', 'spent', 'created_at', 'updated_at']
    
    def get_task_count(self, obj):
        return obj.task_count
    
    def get_completed_task_count(self, obj):
        return obj.completed_task_count


class ProjectDetailSerializer(serializers.ModelSerializer):
    members = ProjectMemberSerializer(source='project_members', many=True, read_only=True)
    manager_name = serializers.CharField(source='manager.full_name', read_only=True)
    client_name = serializers.CharField(source='client.company_name', read_only=True)
    
    class Meta:
        model = Project
        fields = '__all__'
        read_only_fields = ['id', 'progress', 'spent', 'created_at', 'updated_at', 'created_by']


class TaskSerializer(serializers.ModelSerializer):
    assignee_name = serializers.CharField(source='assignee.full_name', read_only=True)
    project_name = serializers.CharField(source='project.name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    priority_display = serializers.CharField(source='get_priority_display', read_only=True)
    
    class Meta:
        model = Task
        fields = ['id', 'task_code', 'title', 'description', 'project', 'project_name',
                  'assignee', 'assignee_name', 'priority', 'priority_display', 'status',
                  'status_display', 'progress', 'due_date', 'completed_at', 'delay_days',
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'task_code', 'created_at', 'updated_at', 'delay_days']


class KPIMetricSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source='employee.full_name', read_only=True)
    
    class Meta:
        model = KPIMetric
        fields = ['id', 'employee', 'employee_name', 'period', 'category', 'metric_name',
                  'target_value', 'actual_value', 'score', 'weight', 'notes', 'created_at']
        read_only_fields = ['id', 'score', 'created_at']
    
    def create(self, validated_data):
        kpi = super().create(validated_data)
        kpi.calculate_score()
        return kpi
    
    def update(self, instance, validated_data):
        instance = super().update(instance, validated_data)
        instance.calculate_score()
        return instance


class AttendanceSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source='employee.full_name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    is_present = serializers.SerializerMethodField()
    
    class Meta:
        model = Attendance
        fields = ['id', 'employee', 'employee_name', 'date', 'status', 'status_display',
                  'check_in', 'check_out', 'is_present', 'notes', 'created_at']
        read_only_fields = ['id', 'created_at']
    
    def get_is_present(self, obj):
        return obj.is_present


class FeedbackSerializer(serializers.ModelSerializer):
    from_user_name = serializers.CharField(source='from_user.full_name', read_only=True)
    project_name = serializers.CharField(source='project.name', read_only=True)
    type_display = serializers.CharField(source='get_feedback_type_display', read_only=True)
    sentiment_display = serializers.CharField(source='get_sentiment_display', read_only=True)
    
    class Meta:
        model = Feedback
        fields = ['id', 'from_user', 'from_user_name', 'feedback_type', 'type_display',
                  'subject', 'message', 'rating', 'sentiment', 'sentiment_display',
                  'sentiment_score', 'project', 'project_name', 'is_anonymous', 'created_at']
        read_only_fields = ['id', 'sentiment', 'sentiment_score', 'created_at']


class MilestoneSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = Milestone
        fields = ['id', 'project', 'project_name', 'title', 'description', 'status',
                  'status_display', 'due_date', 'completed_at', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
