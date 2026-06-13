"""
Analytics App Admin Interface
"""
from django.contrib import admin
from .models import ActivityLog, PerformancePrediction, DashboardMetric, NotificationQueue


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    """Activity log admin"""
    list_display = ('action', 'entity', 'user_name', 'created_at', 'ip_address')
    list_filter = ('action', 'entity', 'created_at')
    search_fields = ('user__email', 'action', 'entity')
    ordering = ('-created_at',)
    readonly_fields = ('id', 'created_at')
    
    def user_name(self, obj):
        return obj.user.full_name if obj.user else 'System'
    user_name.short_description = 'User'


@admin.register(PerformancePrediction)
class PerformancePredictionAdmin(admin.ModelAdmin):
    """Performance prediction admin"""
    list_display = ('employee_name', 'prediction_period', 'predicted_score', 'risk_level', 'created_at')
    list_filter = ('prediction_period', 'risk_level', 'prediction_label')
    search_fields = ('employee__user__first_name', 'prediction_period')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'features_used')
    
    def employee_name(self, obj):
        return obj.employee.full_name
    employee_name.short_description = 'Employee'


@admin.register(DashboardMetric)
class DashboardMetricAdmin(admin.ModelAdmin):
    """Dashboard metric admin"""
    list_display = ('metric_name', 'metric_key', 'last_updated')
    list_filter = ('last_updated',)
    search_fields = ('metric_name', 'metric_key')
    readonly_fields = ('last_updated',)


@admin.register(NotificationQueue)
class NotificationQueueAdmin(admin.ModelAdmin):
    """Notification queue admin"""
    list_display = ('recipient_user_email', 'notif_type', 'status', 'created_at', 'sent_at')
    list_filter = ('status', 'notif_type', 'created_at')
    search_fields = ('recipient_user__email', 'subject')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'sent_at', 'last_attempt')
    
    def recipient_user_email(self, obj):
        return obj.recipient_user.email
    recipient_user_email.short_description = 'Recipient'
