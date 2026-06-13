"""
Analytics URLs
Dashboard and analytics routing
"""
from django.urls import path
from . import views

app_name = 'analytics'

urlpatterns = [
    # Dashboards
    path('dashboard/admin/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/employee/', views.employee_dashboard, name='employee_dashboard'),
    
    # Analytics
    path('kpi/', views.kpi_analytics, name='kpi_analytics'),
    path('attendance/', views.attendance_analytics, name='attendance_analytics'),
    path('projects/', views.project_analytics, name='project_analytics'),
    path('feedback/', views.feedback_analytics, name='feedback_analytics'),
    
    # AI
    path('ai/predictions/', views.ai_predictions, name='ai_predictions'),
    path('ai/sentiment/', views.analyze_sentiment, name='analyze_sentiment'),
]
