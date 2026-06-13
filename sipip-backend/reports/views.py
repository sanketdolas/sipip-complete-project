"""
Reports Views
PDF and Excel report generation
"""
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.http import FileResponse
from django.utils import timezone
from django.db.models import Avg
from io import BytesIO
import logging

from projects.models import Project, KPIMetric, Attendance
from accounts.models import Employee
from accounts.permissions import IsAdmin

logger = logging.getLogger(__name__)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdmin])
def generate_kpi_report_pdf(request):
    """
    Generate KPI performance report as PDF
    """
    period = request.query_params.get('period', 'Q4 2024')
    
    try:
        from ai_engine.pdf_generator import PerformanceReportPDF
        
        # Gather data
        kpi_data = []
        for emp in Employee.objects.select_related('user').all():
            metrics = KPIMetric.objects.filter(employee=emp)
            if metrics.exists():
                q1 = metrics.filter(period='Q1').aggregate(Avg('score'))['score__avg'] or 0
                q2 = metrics.filter(period='Q2').aggregate(Avg('score'))['score__avg'] or 0
                q3 = metrics.filter(period='Q3').aggregate(Avg('score'))['score__avg'] or 0
                q4 = metrics.filter(period='Q4').aggregate(Avg('score'))['score__avg'] or 0
                
                kpi_data.append({
                    'name': emp.full_name,
                    'dept': emp.department,
                    'q1': int(q1),
                    'q2': int(q2),
                    'q3': int(q3),
                    'q4': int(q4),
                    'avg': int((q1 + q2 + q3 + q4) / 4),
                    'targets_met': metrics.count(),
                    'targets': 10,  # Default
                })
        
        # Generate PDF
        pdf = PerformanceReportPDF(
            title=f"Employee Performance Report — {period}",
            subtitle="AI-Powered Analytics & KPI Assessment"
        )
        pdf.add_section("Key Performance Indicators")
        pdf.add_kpi_summary(kpi_data)
        
        pdf_bytes = pdf.build()
        
        # Return file
        response = FileResponse(
            BytesIO(pdf_bytes),
            content_type='application/pdf'
        )
        response['Content-Disposition'] = f'attachment; filename="KPI_Report_{period}.pdf"'
        
        return response
    
    except Exception as e:
        logger.error(f'PDF generation error: {str(e)}')
        return Response(
            {'error': 'Failed to generate PDF report'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdmin])
def generate_kpi_report_excel(request):
    """
    Generate KPI report as Excel file
    """
    try:
        from ai_engine.excel_generator import generate_kpi_excel
        
        # Gather data
        kpi_data = []
        for emp in Employee.objects.select_related('user').all():
            metrics = KPIMetric.objects.filter(employee=emp)
            if metrics.exists():
                q1 = metrics.filter(period='Q1').aggregate(Avg('score'))['score__avg'] or 0
                q2 = metrics.filter(period='Q2').aggregate(Avg('score'))['score__avg'] or 0
                q3 = metrics.filter(period='Q3').aggregate(Avg('score'))['score__avg'] or 0
                q4 = metrics.filter(period='Q4').aggregate(Avg('score'))['score__avg'] or 0
                
                kpi_data.append({
                    'name': emp.full_name,
                    'dept': emp.department,
                    'q1': int(q1),
                    'q2': int(q2),
                    'q3': int(q3),
                    'q4': int(q4),
                    'avg': int((q1 + q2 + q3 + q4) / 4),
                    'targets_met': metrics.count(),
                    'targets': 10,
                })
        
        # Generate Excel
        excel_bytes = generate_kpi_excel(None, kpi_data)
        
        # Return file
        response = FileResponse(
            BytesIO(excel_bytes),
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = 'attachment; filename="KPI_Report.xlsx"'
        
        return response
    
    except Exception as e:
        logger.error(f'Excel generation error: {str(e)}')
        return Response(
            {'error': 'Failed to generate Excel report'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def generate_attendance_report(request):
    """
    Generate attendance summary report
    """
    try:
        from datetime import datetime, timedelta
        
        days = int(request.query_params.get('days', 30))
        start_date = timezone.now().date() - timedelta(days=days)
        
        # Gather attendance data
        attendance_data = []
        for emp in Employee.objects.select_related('user').all():
            records = Attendance.objects.filter(
                employee=emp,
                date__gte=start_date
            )
            
            total = records.count()
            present = records.filter(status__in=['present', 'wfh', 'half_day']).count()
            rate = (present / total * 100) if total > 0 else 0
            
            attendance_data.append({
                'employee': emp.full_name,
                'department': emp.department,
                'total_days': total,
                'present_days': present,
                'attendance_rate': round(rate, 2),
            })
        
        return Response({
            'period_days': days,
            'generated_at': timezone.now().isoformat(),
            'data': attendance_data,
        })
    
    except Exception as e:
        logger.error(f'Report error: {str(e)}')
        return Response(
            {'error': 'Failed to generate report'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdmin])
def generate_project_summary(request):
    """
    Generate project summary report
    """
    try:
        # Gather project data
        projects = Project.objects.select_related('client', 'manager')
        
        project_data = []
        for proj in projects:
            project_data.append({
                'name': proj.name,
                'client': proj.client.company_name if proj.client else 'N/A',
                'manager': proj.manager.full_name if proj.manager else 'N/A',
                'status': proj.get_status_display(),
                'progress': proj.progress,
                'budget': float(proj.budget) if proj.budget else 0,
                'spent': float(proj.spent),
                'tasks_total': proj.task_count,
                'tasks_completed': proj.completed_task_count,
            })
        
        return Response({
            'generated_at': timezone.now().isoformat(),
            'project_count': len(project_data),
            'projects': project_data,
        })
    
    except Exception as e:
        logger.error(f'Report error: {str(e)}')
        return Response(
            {'error': 'Failed to generate report'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_reports(request):
    """
    List available reports
    """
    reports = [
        {
            'id': 'kpi_report',
            'name': 'KPI Performance Report',
            'description': 'Employee KPI metrics and performance analysis',
            'formats': ['pdf', 'excel'],
            'permissions': ['admin'],
        },
        {
            'id': 'attendance_report',
            'name': 'Attendance Summary',
            'description': 'Employee attendance records and rates',
            'formats': ['json'],
            'permissions': ['admin'],
        },
        {
            'id': 'project_summary',
            'name': 'Project Summary',
            'description': 'All projects status and progress',
            'formats': ['json'],
            'permissions': ['admin'],
        },
    ]
    
    return Response({
        'reports': reports,
    })
