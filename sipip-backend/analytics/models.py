"""
Analytics App Models
Activity logging and performance prediction storage
"""
from django.db import models
from django.contrib.postgres.fields import JSONField
from accounts.models import User, Employee
import uuid


class ActivityLog(models.Model):
    """Activity log for audit trail"""
    
    # Basic info
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='activity_logs')
    action = models.CharField(max_length=255, db_index=True)
    
    # Entity reference
    entity = models.CharField(max_length=100, db_index=True)
    entity_id = models.CharField(max_length=100, blank=True)
    
    # Details
    details = models.JSONField(null=True, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.CharField(max_length=500, blank=True)
    
    # Timestamp
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    
    class Meta:
        db_table = 'activity_logs'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'created_at']),
            models.Index(fields=['action', 'created_at']),
            models.Index(fields=['entity', 'entity_id']),
        ]
        verbose_name = 'Activity Log'
        verbose_name_plural = 'Activity Logs'
    
    def __str__(self):
        return f"{self.action} by {self.user.full_name if self.user else 'Unknown'} on {self.created_at}"


class PerformancePrediction(models.Model):
    """Stored performance predictions from ML model"""
    
    RISK_LEVELS = [
        ('low', 'Low Risk'),
        ('medium', 'Medium Risk'),
        ('high', 'High Risk'),
    ]
    
    PERFORMANCE_LABELS = [
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low'),
    ]
    
    # Relationship
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='performance_predictions')
    
    # Prediction info
    prediction_period = models.CharField(max_length=20, db_index=True)  # e.g., 2025-Q1
    model_type = models.CharField(max_length=100)  # e.g., random_forest
    model_version = models.CharField(max_length=20)  # e.g., 1.0
    
    # Prediction results
    predicted_score = models.DecimalField(max_digits=5, decimal_places=2)
    confidence_score = models.DecimalField(max_digits=5, decimal_places=2)
    risk_level = models.CharField(max_length=20, choices=RISK_LEVELS)
    prediction_label = models.CharField(max_length=50, choices=PERFORMANCE_LABELS)
    
    # Features used
    features_used = models.JSONField()  # Dictionary of feature values
    
    # Recommendations
    recommendations = models.TextField(blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'performance_predictions'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['employee', 'prediction_period']),
            models.Index(fields=['prediction_period']),
        ]
        verbose_name = 'Performance Prediction'
        verbose_name_plural = 'Performance Predictions'
    
    def __str__(self):
        return f"{self.employee.full_name} - {self.prediction_period} ({self.prediction_label})"


class DashboardMetric(models.Model):
    """Cached dashboard metrics for performance"""
    
    # Metric info
    metric_key = models.CharField(max_length=100, unique=True, db_index=True)
    metric_name = models.CharField(max_length=255)
    
    # Data
    value = models.JSONField()
    
    # Metadata
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'dashboard_metrics'
        verbose_name = 'Dashboard Metric'
        verbose_name_plural = 'Dashboard Metrics'
    
    def __str__(self):
        return self.metric_name


class NotificationQueue(models.Model):
    """Notification queue for async sending"""
    
    TYPE_CHOICES = [
        ('email', 'Email'),
        ('sms', 'SMS'),
        ('push', 'Push Notification'),
        ('in_app', 'In-App'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('sent', 'Sent'),
        ('failed', 'Failed'),
    ]
    
    # Recipient
    recipient_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    
    # Notification
    notif_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    subject = models.CharField(max_length=255)
    body = models.TextField()
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', db_index=True)
    
    # Attempts
    retry_count = models.IntegerField(default=0)
    last_attempt = models.DateTimeField(null=True, blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    sent_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'notification_queue'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status', 'created_at']),
            models.Index(fields=['recipient_user']),
        ]
        verbose_name = 'Notification'
        verbose_name_plural = 'Notifications'
    
    def __str__(self):
        return f"{self.subject} to {self.recipient_user.email}"
