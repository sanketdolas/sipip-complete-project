"""
Analytics Views
Dashboard endpoints, AI predictions, sentiment analysis
"""
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Avg, Q, Sum
from django.utils import timezone
from datetime import timedelta
import logging

from accounts.models import Employee
from projects.models import Project, Task, KPIMetric, Attendance, Feedback
from .models import ActivityLog, PerformancePrediction
from accounts.permissions import IsAdmin

logger = logging.getLogger(__name__)


# ─────────────────────────────────────────────────────
# ADMIN DASHBOARD
# ─────────────────────────────────────────────────────

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdmin])
def admin_dashboard(request):
    """
    Admin dashboard overview
    Summary statistics and quick metrics
    """
    now = timezone.now()
    thirty_days_ago = now - timedelta(days=30)
    
    # Employee metrics
    total_employees = Employee.objects.count()
    active_projects = Project.objects.filter(status='active').count()
    
    # Task metrics
    total_tasks = Task.objects.count()
    pending_tasks = Task.objects.filter(status='pending').count()
    overdue_tasks = Task.objects.filter(
        due_date__lt=now.date(),
        status__in=['pending', 'active']
    ).count()
    
    # KPI metrics
    avg_kpi = KPIMetric.objects.aggregate(avg=Avg('score'))['avg'] or 0
    
    # Attendance metrics
    attendance_records = Attendance.objects.filter(date__gte=thirty_days_ago.date())
    avg_attendance = calculate_attendance_rate(attendance_records)
    
    # Feedback metrics
    feedback_data = Feedback.objects.all()
    sentiment_summary = {
        'positive': feedback_data.filter(sentiment='positive').count(),
        'neutral': feedback_data.filter(sentiment='neutral').count(),
        'negative': feedback_data.filter(sentiment='negative').count(),
    }
    
    return Response({
        'summary': {
            'total_employees': total_employees,
            'active_projects': active_projects,
            'total_tasks': total_tasks,
            'pending_tasks': pending_tasks,
            'overdue_tasks': overdue_tasks,
            'avg_kpi_score': round(float(avg_kpi), 2),
            'avg_attendance': round(avg_attendance, 2),
        },
        'feedback': sentiment_summary,
        'timestamp': now.isoformat(),
    })


# ─────────────────────────────────────────────────────
# EMPLOYEE DASHBOARD
# ─────────────────────────────────────────────────────

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def employee_dashboard(request):
    """
    Employee personal dashboard
    """
    user = request.user
    
    if not user.is_employee():
        return Response({'error': 'Not an employee'}, status=status.HTTP_403_FORBIDDEN)
    
    try:
        employee = user.employee
    except Employee.DoesNotExist:
        return Response({'error': 'Employee profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    # Task data
    my_tasks = Task.objects.filter(assignee=employee)
    task_summary = {
        'total': my_tasks.count(),
        'completed': my_tasks.filter(status='completed').count(),
        'active': my_tasks.filter(status='active').count(),
        'pending': my_tasks.filter(status='pending').count(),
    }
    
    # KPI data
    latest_kpi = KPIMetric.objects.filter(employee=employee).first()
    
    # Attendance
    thirty_days_ago = timezone.now().date() - timedelta(days=30)
    attendance_rate = calculate_employee_attendance_rate(employee, thirty_days_ago)
    
    # Project data
    projects = employee.employee_projects.all()
    
    return Response({
        'employee': {
            'id': employee.employee_id,
            'name': employee.full_name,
            'department': employee.department,
            'designation': employee.designation,
        },
        'tasks': task_summary,
        'kpi': {
            'current_score': float(employee.current_kpi_score),
            'latest': {
                'period': latest_kpi.period if latest_kpi else None,
                'score': float(latest_kpi.score) if latest_kpi and latest_kpi.score else None,
            } if latest_kpi else None,
        },
        'attendance': {
            'rate': round(attendance_rate, 2),
            'period_days': 30,
        },
        'projects': projects.count(),
    })


# ─────────────────────────────────────────────────────
# ANALYTICS ENDPOINTS
# ─────────────────────────────────────────────────────

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def kpi_analytics(request):
    """
    KPI analytics across employees
    """
    period = request.query_params.get('period')
    
    kpis = KPIMetric.objects.select_related('employee')
    
    if period:
        kpis = kpis.filter(period=period)
    
    # Summary stats
    stats = kpis.aggregate(
        avg_score=Avg('score'),
        max_score=Count('score'),
        total_records=Count('id')
    )
    
    # By employee
    by_employee = kpis.values(
        'employee__user__first_name',
        'employee__user__last_name'
    ).annotate(
        avg_score=Avg('score'),
        metric_count=Count('id')
    ).order_by('-avg_score')
    
    return Response({
        'summary': stats,
        'by_employee': list(by_employee),
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def attendance_analytics(request):
    """
    Attendance analytics
    """
    days = int(request.query_params.get('days', 30))
    start_date = timezone.now().date() - timedelta(days=days)
    
    attendance_data = Attendance.objects.filter(date__gte=start_date)
    
    # By status
    by_status = attendance_data.values('status').annotate(count=Count('id'))
    
    # By employee
    by_employee = attendance_data.values(
        'employee__user__first_name',
        'employee__user__last_name'
    ).annotate(
        total=Count('id'),
        present=Count('id', filter=Q(status__in=['present', 'wfh', 'half_day'])),
        rate=Count('id', filter=Q(status__in=['present', 'wfh', 'half_day'])) * 100.0 / Count('id')
    ).order_by('-rate')
    
    return Response({
        'period_days': days,
        'by_status': list(by_status),
        'by_employee': list(by_employee),
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def project_analytics(request):
    """
    Project analytics and status
    """
    projects_qs = Project.objects.all()
    
    # Status distribution
    by_status = projects_qs.values('status').annotate(count=Count('id'))
    
    # Progress summary
    progress_data = projects_qs.aggregate(
        total=Count('id'),
        avg_progress=Avg('progress')
    )
    
    # Budget summary
    budget_summary = projects_qs.aggregate(
        total_budget=Sum('budget'),
        total_spent=Sum('spent')
    )
    
    return Response({
        'by_status': list(by_status),
        'progress': progress_data,
        'budget': budget_summary,
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def feedback_analytics(request):
    """
    Feedback and sentiment analytics
    """
    feedback_data = Feedback.objects.all()
    
    # By type
    by_type = feedback_data.values('feedback_type').annotate(count=Count('id'))
    
    # By sentiment
    by_sentiment = feedback_data.values('sentiment').annotate(
        count=Count('id'),
        avg_rating=Avg('rating')
    )
    
    # Rating distribution
    by_rating = feedback_data.values('rating').annotate(count=Count('id')).order_by('rating')
    
    return Response({
        'total': feedback_data.count(),
        'by_type': list(by_type),
        'by_sentiment': list(by_sentiment),
        'by_rating': list(by_rating),
    })


# ─────────────────────────────────────────────────────
# AI PREDICTIONS
# ─────────────────────────────────────────────────────

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdmin])
def ai_predictions(request):
    """
    Get AI performance predictions for all employees
    """
    try:
        from ai_engine.predictor import PerformancePredictor
        
        predictor = PerformancePredictor(model_type='random_forest')
        results = []
        
        for employee in Employee.objects.select_related('user').all():
            features = extract_employee_features(employee)
            prediction = predictor.predict(features)
            
            results.append({
                'employee_id': str(employee.id),
                'employee_name': employee.full_name,
                'department': employee.department,
                'features': features,
                'prediction': prediction,
            })
        
        return Response({
            'predictions': results,
            'feature_importance': predictor.get_feature_importance(),
            'model_info': {
                'type': 'random_forest',
                'trained': True,
            },
        })
    
    except Exception as e:
        logger.error(f'AI prediction error: {str(e)}')
        return Response(
            {'error': 'Failed to generate predictions'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def analyze_sentiment(request):
    """
    Analyze sentiment of text
    """
    text = request.data.get('text', '')
    
    if not text:
        return Response(
            {'error': 'Text field is required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        from ai_engine.sentiment import SentimentAnalyzer
        analyzer = SentimentAnalyzer()
        result = analyzer.analyze(text)
        
        return Response(result)
    
    except Exception as e:
        logger.error(f'Sentiment analysis error: {str(e)}')
        return Response(
            {'error': 'Sentiment analysis failed'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


# ─────────────────────────────────────────────────────
# UTILITY FUNCTIONS
# ─────────────────────────────────────────────────────

def calculate_attendance_rate(attendance_records):
    """Calculate overall attendance rate"""
    if not attendance_records.exists():
        return 0.0
    
    total = attendance_records.count()
    present = attendance_records.filter(status__in=['present', 'wfh', 'half_day']).count()
    
    return (present / total * 100) if total > 0 else 0.0


def calculate_employee_attendance_rate(employee, start_date):
    """Calculate attendance rate for an employee"""
    records = Attendance.objects.filter(
        employee=employee,
        date__gte=start_date
    )
    
    return calculate_attendance_rate(records)


def extract_employee_features(employee):
    """Extract features for ML prediction"""
    # Attendance
    thirty_days_ago = timezone.now().date() - timedelta(days=30)
    att_records = Attendance.objects.filter(
        employee=employee,
        date__gte=thirty_days_ago
    )
    attendance_rate = calculate_attendance_rate(att_records)
    
    # Tasks
    tasks = Task.objects.filter(assignee=employee)
    total_tasks = tasks.count() or 1
    completed_tasks = tasks.filter(status='completed').count()
    task_completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
    
    # Delays
    delayed_tasks = tasks.filter(delay_days__gt=0).count()
    delay_rate = (delayed_tasks / total_tasks * 100) if total_tasks > 0 else 0
    
    # Feedback
    feedback = Feedback.objects.filter(from_user=employee.user)
    avg_sentiment = feedback.aggregate(Avg('sentiment_score'))['sentiment_score__avg'] or 0
    
    # KPI
    kpi = KPIMetric.objects.filter(employee=employee).aggregate(Avg('score'))['score__avg'] or 70
    
    # Projects
    projects_count = employee.employee_projects.count()
    
    return {
        'attendance_rate': round(attendance_rate, 1),
        'task_completion_rate': round(task_completion_rate, 1),
        'delay_rate': round(delay_rate, 1),
        'feedback_score': round(float(avg_sentiment), 3),
        'kpi_score': round(float(kpi), 1),
        'projects_count': projects_count,
    }
