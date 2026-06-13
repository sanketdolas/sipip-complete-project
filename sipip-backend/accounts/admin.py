"""
Accounts App Admin Interface
Register models and customize admin panels
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from .models import User, Employee, Stakeholder


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Custom User admin"""
    list_display = ('email', 'full_name', 'role_badge', 'is_active', 'is_verified', 'date_joined')
    list_filter = ('role', 'is_active', 'is_verified', 'date_joined')
    search_fields = ('email', 'first_name', 'last_name')
    ordering = ('-date_joined',)
    
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'avatar', 'bio', 'phone')}),
        ('Permissions', {'fields': ('role', 'is_active', 'is_staff', 'is_superuser', 'is_verified', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'first_name', 'last_name', 'role'),
        }),
    )
    
    def role_badge(self, obj):
        """Display role as colored badge"""
        colors = {
            'admin': '#6c63ff',
            'employee': '#00d4aa',
            'stakeholder': '#ff6584',
        }
        color = colors.get(obj.role, '#999')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 20px; font-size: 11px; font-weight: bold;">{}</span>',
            color,
            obj.get_role_display()
        )
    role_badge.short_description = 'Role'


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    """Employee admin"""
    list_display = ('full_name', 'employee_id', 'department', 'designation', 'current_kpi_score', 'join_date')
    list_filter = ('department', 'join_date')
    search_fields = ('user__first_name', 'user__last_name', 'employee_id', 'department')
    ordering = ('user__first_name',)
    
    fieldsets = (
        ('User Link', {'fields': ('user',)}),
        ('Employee Info', {'fields': ('employee_id', 'department', 'designation')}),
        ('Contact', {'fields': ('phone', 'address')}),
        ('Career', {'fields': ('join_date', 'end_date', 'salary', 'manager')}),
        ('Performance', {'fields': ('current_kpi_score', 'total_projects', 'total_tasks_completed')}),
    )
    
    readonly_fields = ('total_projects', 'total_tasks_completed')


@admin.register(Stakeholder)
class StakeholderAdmin(admin.ModelAdmin):
    """Stakeholder admin"""
    list_display = ('company_name', 'industry', 'contact_name', 'phone', 'contract_value')
    list_filter = ('industry',)
    search_fields = ('company_name', 'contact_name', 'user__email')
    
    fieldsets = (
        ('User Link', {'fields': ('user',)}),
        ('Company Info', {'fields': ('company_name', 'industry', 'website')}),
        ('Contact', {'fields': ('contact_name', 'contact_email', 'phone', 'address')}),
        ('Contract', {'fields': ('contract_value', 'contract_start_date', 'contract_end_date')}),
    )
