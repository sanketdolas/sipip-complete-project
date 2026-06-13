"""
Projects App Models
Project management, tasks, KPIs, attendance, feedback
"""
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
from django.dispatch import receiver
from django.db.models.signals import post_save, pre_save
from accounts.models import User, Employee, Stakeholder
import uuid


class Project(models.Model):
    """Project model for managing client projects"""
    
    STATUS_CHOICES = [
        ('planning', 'Planning'),
        ('active', 'Active'),
        ('on_hold', 'On Hold'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    # Basic info
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255, db_index=True)
    description = models.TextField(blank=True)
    
    # Relationships
    client = models.ForeignKey(
        Stakeholder, null=True, blank=True,
        on_delete=models.SET_NULL, related_name='projects'
    )
    manager = models.ForeignKey(
        Employee, null=True, blank=True,
        on_delete=models.SET_NULL, related_name='managed_projects'
    )
    members = models.ManyToManyField(
        Employee, through='ProjectMember',
        related_name='employee_projects'
    )
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planning', db_index=True)
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium', db_index=True)
    
    # Financials
    budget = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    spent = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    # Dates
    start_date = models.DateField(null=True, blank=True)
    deadline = models.DateField(null=True, blank=True)
    
    # Progress
    progress = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, null=True, on_delete=models.SET_NULL, related_name='created_projects')
    
    class Meta:
        db_table = 'projects'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['priority']),
            models.Index(fields=['client']),
        ]
        verbose_name = 'Project'
        verbose_name_plural = 'Projects'
    
    def __str__(self):
        return f"{self.name} ({self.status})"
    
    def update_progress(self):
        """Calculate progress from task completion"""
        tasks = self.tasks.exclude(status='cancelled')
        if tasks.exists():
            completed = tasks.filter(status='completed').count()
            self.progress = int((completed / tasks.count()) * 100)
            self.save(update_fields=['progress'])
    
    @property
    def task_count(self):
        return self.tasks.exclude(status='cancelled').count()
    
    @property
    def completed_task_count(self):
        return self.tasks.filter(status='completed').count()
    
    @property
    def budget_remaining(self):
        if self.budget:
            return float(self.budget) - float(self.spent)
        return None


class ProjectMember(models.Model):
    """Project team member mapping"""
    
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='project_members')
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    role = models.CharField(max_length=100, blank=True)
    joined_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'project_members'
        unique_together = ('project', 'employee')
        verbose_name = 'Project Member'
        verbose_name_plural = 'Project Members'
    
    def __str__(self):
        return f"{self.employee.full_name} → {self.project.name}"


class Task(models.Model):
    """Task/Work item model"""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('active', 'Active'),
        ('review', 'Under Review'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    # Basic info
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task_code = models.CharField(max_length=20, unique=True, db_index=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    
    # Relationships
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks')
    assignee = models.ForeignKey(
        Employee, null=True, blank=True,
        on_delete=models.SET_NULL, related_name='assigned_tasks'
    )
    created_by = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)
    
    # Status
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium', db_index=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', db_index=True)
    progress = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    
    # Dates
    due_date = models.DateField(null=True, blank=True, db_index=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    delay_days = models.IntegerField(default=0)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'tasks'
        ordering = ['due_date', '-priority']
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['priority']),
            models.Index(fields=['project']),
            models.Index(fields=['assignee']),
        ]
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'
    
    def __str__(self):
        return f"{self.task_code}: {self.title}"
    
    def save(self, *args, **kwargs):
        # Auto-generate task code
        if not self.task_code:
            count = Task.objects.count()
            self.task_code = f"T{str(count + 1).zfill(4)}"
        
        # Calculate delay
        if self.due_date:
            days_late = (timezone.now().date() - self.due_date).days
            if days_late > 0 and self.status != 'completed':
                self.delay_days = days_late
        
        super().save(*args, **kwargs)
        
        # Update project progress
        self.project.update_progress()


class KPIMetric(models.Model):
    """Key Performance Indicator metric"""
    
    # Relationship
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='kpi_metrics')
    
    # Period & Category
    period = models.CharField(max_length=20, db_index=True)  # e.g., "2024-Q4"
    category = models.CharField(max_length=100, blank=True)
    metric_name = models.CharField(max_length=200)
    
    # Values
    target_value = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    actual_value = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    weight = models.DecimalField(max_digits=5, decimal_places=2, default=1.0)
    
    # Notes
    notes = models.TextField(blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'kpi_metrics'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['employee', 'period']),
            models.Index(fields=['period']),
        ]
        verbose_name = 'KPI Metric'
        verbose_name_plural = 'KPI Metrics'
    
    def __str__(self):
        return f"{self.employee.full_name} - {self.metric_name} ({self.period})"
    
    def calculate_score(self):
        """Calculate KPI score based on actual vs target"""
        if self.target_value and self.actual_value and float(self.target_value) > 0:
            score = (float(self.actual_value) / float(self.target_value)) * 100
            self.score = min(score, 100)  # Cap at 100%
            self.save(update_fields=['score'])
            return self.score
        return None


class Attendance(models.Model):
    """Employee attendance record"""
    
    STATUS_CHOICES = [
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('half_day', 'Half Day'),
        ('wfh', 'Work From Home'),
        ('leave', 'On Leave'),
    ]
    
    # Relationship
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='attendance_records')
    
    # Date & Status
    date = models.DateField(db_index=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='present')
    
    # Time
    check_in = models.TimeField(null=True, blank=True)
    check_out = models.TimeField(null=True, blank=True)
    
    # Notes
    notes = models.TextField(blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'attendance'
        unique_together = ('employee', 'date')
        ordering = ['-date']
        indexes = [
            models.Index(fields=['employee', 'date']),
            models.Index(fields=['date']),
        ]
        verbose_name = 'Attendance'
        verbose_name_plural = 'Attendance'
    
    def __str__(self):
        return f"{self.employee.full_name} - {self.date} ({self.status})"
    
    @property
    def is_present(self):
        return self.status in ['present', 'wfh', 'half_day']


class Feedback(models.Model):
    """Feedback from employees and stakeholders"""
    
    TYPE_CHOICES = [
        ('employee', 'Employee'),
        ('stakeholder', 'Stakeholder'),
        ('internal', 'Internal'),
    ]
    
    SENTIMENT_CHOICES = [
        ('positive', 'Positive'),
        ('neutral', 'Neutral'),
        ('negative', 'Negative'),
    ]
    
    # Basic info
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    from_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='feedback_given')
    feedback_type = models.CharField(max_length=20, choices=TYPE_CHOICES, db_index=True)
    
    # Content
    subject = models.CharField(max_length=255, blank=True)
    message = models.TextField()
    
    # Rating
    rating = models.IntegerField(null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(5)])
    
    # Sentiment Analysis
    sentiment = models.CharField(max_length=20, choices=SENTIMENT_CHOICES, blank=True, db_index=True)
    sentiment_score = models.DecimalField(max_digits=5, decimal_places=3, null=True, blank=True)
    
    # Relationship
    project = models.ForeignKey(Project, null=True, blank=True, on_delete=models.SET_NULL, related_name='feedback')
    
    # Options
    is_anonymous = models.BooleanField(default=False)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'feedback'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['from_user']),
            models.Index(fields=['sentiment']),
            models.Index(fields=['feedback_type']),
        ]
        verbose_name = 'Feedback'
        verbose_name_plural = 'Feedback'
    
    def __str__(self):
        return f"Feedback from {self.from_user.full_name} ({self.feedback_type})"


class Milestone(models.Model):
    """Project milestone/milestone tracking"""
    
    STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('missed', 'Missed'),
    ]
    
    # Relationship
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='milestones')
    
    # Info
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming')
    
    # Dates
    due_date = models.DateField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'milestones'
        ordering = ['due_date']
        verbose_name = 'Milestone'
        verbose_name_plural = 'Milestones'
    
    def __str__(self):
        return f"{self.project.name} - {self.title}"
