"""
Projects App Admin Interface
"""
from django.contrib import admin
from .models import Project, ProjectMember, Task, KPIMetric, Attendance, Feedback, Milestone


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Project admin"""
    list_display = ('name', 'client_name', 'status_badge', 'priority', 'progress', 'deadline')
    list_filter = ('status', 'priority', 'client')
    search_fields = ('name', 'description', 'client__company_name')
    ordering = ('-created_at',)
    readonly_fields = ('progress', 'created_at', 'updated_at', 'created_by')
    
    fieldsets = (
        ('Project Info', {'fields': ('name', 'description')}),
        ('Team', {'fields': ('client', 'manager', 'created_by')}),
        ('Status', {'fields': ('status', 'priority', 'progress')}),
        ('Dates', {'fields': ('start_date', 'deadline')}),
        ('Budget', {'fields': ('budget', 'spent')}),
        ('Metadata', {'fields': ('created_at', 'updated_at')}),
    )
    
    def status_badge(self, obj):
        colors = {
            'planning': '#999',
            'active': '#2ecc71',
            'on_hold': '#f39c12',
            'completed': '#3498db',
            'cancelled': '#e74c3c',
        }
        color = colors.get(obj.status, '#999')
        return f'<span style="background: {color}; color: white; padding: 3px 10px; border-radius: 20px; font-size: 11px;">{obj.get_status_display()}</span>'
    status_badge.short_description = 'Status'
    status_badge.allow_tags = True
    
    def client_name(self, obj):
        return obj.client.company_name if obj.client else '-'
    client_name.short_description = 'Client'


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Task admin"""
    list_display = ('task_code', 'title', 'project', 'assignee_name', 'status', 'priority', 'due_date')
    list_filter = ('status', 'priority', 'project', 'due_date')
    search_fields = ('title', 'task_code', 'project__name')
    ordering = ('due_date', '-priority')
    readonly_fields = ('task_code', 'delay_days', 'created_at', 'updated_at')
    
    def assignee_name(self, obj):
        return obj.assignee.full_name if obj.assignee else '-'
    assignee_name.short_description = 'Assignee'


@admin.register(KPIMetric)
class KPIMetricAdmin(admin.ModelAdmin):
    """KPI Metric admin"""
    list_display = ('employee_name', 'period', 'metric_name', 'target_value', 'actual_value', 'score')
    list_filter = ('period', 'category', 'employee__department')
    search_fields = ('metric_name', 'employee__user__first_name')
    ordering = ('-created_at',)
    readonly_fields = ('score', 'created_at', 'updated_at')
    
    def employee_name(self, obj):
        return obj.employee.full_name
    employee_name.short_description = 'Employee'


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    """Attendance admin"""
    list_display = ('employee_name', 'date', 'status', 'check_in', 'check_out')
    list_filter = ('status', 'date', 'employee__department')
    search_fields = ('employee__user__first_name', 'employee__employee_id')
    ordering = ('-date',)
    date_hierarchy = 'date'
    
    def employee_name(self, obj):
        return obj.employee.full_name
    employee_name.short_description = 'Employee'


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    """Feedback admin"""
    list_display = ('from_user', 'feedback_type', 'sentiment_badge', 'rating', 'project', 'created_at')
    list_filter = ('feedback_type', 'sentiment', 'rating', 'created_at')
    search_fields = ('message', 'subject', 'from_user__email')
    ordering = ('-created_at',)
    readonly_fields = ('sentiment', 'sentiment_score', 'created_at')
    
    def sentiment_badge(self, obj):
        colors = {
            'positive': '#2ecc71',
            'neutral': '#3498db',
            'negative': '#e74c3c',
        }
        color = colors.get(obj.sentiment, '#999')
        if not obj.sentiment:
            return '-'
        return f'<span style="background: {color}; color: white; padding: 3px 10px; border-radius: 20px; font-size: 11px;">{obj.get_sentiment_display()}</span>'
    sentiment_badge.short_description = 'Sentiment'
    sentiment_badge.allow_tags = True


@admin.register(Milestone)
class MilestoneAdmin(admin.ModelAdmin):
    """Milestone admin"""
    list_display = ('project', 'title', 'status', 'due_date', 'completed_at')
    list_filter = ('status', 'project', 'due_date')
    search_fields = ('title', 'project__name')
    ordering = ('due_date',)


@admin.register(ProjectMember)
class ProjectMemberAdmin(admin.ModelAdmin):
    """Project member admin"""
    list_display = ('project', 'employee_name', 'role', 'joined_at')
    list_filter = ('project', 'joined_at')
    search_fields = ('employee__user__first_name', 'project__name')
    
    def employee_name(self, obj):
        return obj.employee.full_name
    employee_name.short_description = 'Employee'
