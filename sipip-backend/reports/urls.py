"""
Reports URLs
Report generation routing
"""
from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    # List reports
    path('list/', views.list_reports, name='list_reports'),
    
    # KPI reports
    path('kpi/pdf/', views.generate_kpi_report_pdf, name='kpi_pdf'),
    path('kpi/excel/', views.generate_kpi_report_excel, name='kpi_excel'),
    
    # Attendance report
    path('attendance/', views.generate_attendance_report, name='attendance'),
    
    # Project report
    path('project-summary/', views.generate_project_summary, name='project_summary'),
]
