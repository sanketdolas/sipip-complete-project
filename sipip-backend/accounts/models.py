"""
Accounts App Models
User management, authentication, employee & stakeholder profiles
"""
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator
import uuid


class UserManager(BaseUserManager):
    """Custom user manager for email-based authentication"""
    
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email address is required')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_verified', True)
        extra_fields.setdefault('role', 'admin')
        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    """Custom User model with role-based access"""
    
    ROLES = [
        ('admin', 'Administrator'),
        ('employee', 'Employee'),
        ('stakeholder', 'Stakeholder'),
    ]
    
    # Basic info
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True, db_index=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    
    # Role & Status
    role = models.CharField(max_length=20, choices=ROLES, default='employee', db_index=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_verified = models.BooleanField(default=False)
    
    # Profile
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio = models.TextField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    
    # Timestamps
    date_joined = models.DateTimeField(default=timezone.now)
    last_login = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    objects = UserManager()
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']
    
    class Meta:
        db_table = 'users'
        ordering = ['-date_joined']
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['role']),
            models.Index(fields=['is_active']),
        ]
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    
    def __str__(self):
        return f"{self.full_name} ({self.get_role_display()})"
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()
    
    def is_employee(self):
        return self.role == 'employee'
    
    def is_stakeholder(self):
        return self.role == 'stakeholder'
    
    def is_admin(self):
        return self.role == 'admin'


class Employee(models.Model):
    """Employee profile linked to User"""
    
    # Link to user
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employee')
    
    # Employee info
    employee_id = models.CharField(max_length=20, unique=True, db_index=True)
    department = models.CharField(max_length=100, db_index=True)
    designation = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    
    # Career info
    join_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)  # For resigned employees
    salary = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    manager = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL, related_name='subordinates')
    
    # Performance metrics
    total_projects = models.IntegerField(default=0)
    total_tasks_completed = models.IntegerField(default=0)
    current_kpi_score = models.DecimalField(max_digits=5, decimal_places=2, default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'employees'
        ordering = ['department', 'designation']
        indexes = [
            models.Index(fields=['department']),
            models.Index(fields=['employee_id']),
            models.Index(fields=['manager']),
        ]
        verbose_name = 'Employee'
        verbose_name_plural = 'Employees'
    
    def __str__(self):
        return f"{self.user.full_name} ({self.employee_id})"
    
    @property
    def full_name(self):
        return self.user.full_name
    
    @property
    def email(self):
        return self.user.email
    
    def is_manager(self):
        return self.subordinates.exists()


class Stakeholder(models.Model):
    """Stakeholder/Client profile linked to User"""
    
    # Link to user
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='stakeholder')
    
    # Company info
    company_name = models.CharField(max_length=255)
    industry = models.CharField(max_length=100, blank=True)
    website = models.URLField(blank=True)
    
    # Contact info
    contact_name = models.CharField(max_length=200, blank=True)
    contact_email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    
    # Business info
    contract_value = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    contract_start_date = models.DateField(null=True, blank=True)
    contract_end_date = models.DateField(null=True, blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'stakeholders'
        ordering = ['company_name']
        verbose_name = 'Stakeholder'
        verbose_name_plural = 'Stakeholders'
    
    def __str__(self):
        return f"{self.company_name} ({self.user.full_name})"
    
    @property
    def email(self):
        return self.user.email
