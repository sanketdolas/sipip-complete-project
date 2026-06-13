"""
Projects Views
Project, task, KPI, attendance, feedback management
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q, Count, Avg
from django.utils import timezone

from .models import Project, Task, KPIMetric, Attendance, Feedback, Milestone
from .serializers import (
    ProjectSerializer, ProjectDetailSerializer, TaskSerializer,
    KPIMetricSerializer, AttendanceSerializer, FeedbackSerializer,
    MilestoneSerializer
)
from accounts.permissions import (
    IsAdmin, IsAdminOrEmployee, IsProjectMember, IsAdminOrAssignee, CanViewProjectAnalytics
)
from analytics.models import ActivityLog


class ProjectViewSet(viewsets.ModelViewSet):
    """
    Project management endpoint
    CRUD operations for projects
    """
    queryset = Project.objects.select_related('client', 'manager', 'created_by').all()
    permission_classes = [IsAuthenticated]
    filterset_fields = ['status', 'priority', 'client']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'deadline', 'progress', 'created_at']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return ProjectDetailSerializer
        return ProjectSerializer
    
    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        
        # Admins see all
        if user.is_admin():
            return qs
        
        # Employees and stakeholders see only their projects
        if user.is_employee():
            return qs.filter(members__user=user) | qs.filter(manager__user=user)
        
        if user.is_stakeholder():
            return qs.filter(client__user=user)
        
        return qs.none()
    
    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        project = serializer.save(created_by=request.user)
        
        ActivityLog.objects.create(
            user=request.user,
            action='Project Created',
            entity='Project',
            entity_id=str(project.id),
        )
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        ActivityLog.objects.create(
            user=request.user,
            action='Project Updated',
            entity='Project',
            entity_id=str(instance.id),
        )
        
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def add_member(self, request, pk=None):
        """Add a member to the project"""
        project = self.get_object()
        employee_id = request.data.get('employee_id')
        role = request.data.get('role', '')
        
        try:
            from accounts.models import Employee
            employee = Employee.objects.get(id=employee_id)
            project.members.add(employee, through_defaults={'role': role})
            
            ActivityLog.objects.create(
                user=request.user,
                action='Project Member Added',
                entity='Project',
                entity_id=str(project.id),
            )
            
            return Response({'success': True, 'message': 'Member added to project'})
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['get'])
    def analytics(self, request, pk=None):
        """Get project analytics"""
        project = self.get_object()
        
        return Response({
            'project': ProjectSerializer(project).data,
            'tasks': {
                'total': project.task_count,
                'completed': project.completed_task_count,
                'completion_rate': project.progress,
            },
            'budget': {
                'total': float(project.budget) if project.budget else 0,
                'spent': float(project.spent),
                'remaining': float(project.budget_remaining) if project.budget_remaining else 0,
            },
            'members_count': project.members.count(),
        })


class TaskViewSet(viewsets.ModelViewSet):
    """
    Task management endpoint
    CRUD operations for tasks
    """
    queryset = Task.objects.select_related('project', 'assignee', 'created_by').all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['project', 'status', 'priority', 'assignee']
    search_fields = ['title', 'task_code', 'description']
    ordering_fields = ['due_date', 'priority', 'progress', 'created_at']
    ordering = ['due_date', '-priority']
    
    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        
        # Admins see all
        if user.is_admin():
            return qs
        
        # Employees see their assigned tasks and project tasks
        if user.is_employee():
            return qs.filter(
                Q(assignee__user=user) |
                Q(project__members__user=user)
            ).distinct()
        
        # Stakeholders see tasks in their projects
        if user.is_stakeholder():
            return qs.filter(project__client__user=user)
        
        return qs.none()
    
    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task = serializer.save(created_by=request.user)
        
        ActivityLog.objects.create(
            user=request.user,
            action='Task Created',
            entity='Task',
            entity_id=str(task.id),
        )
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'])
    def update_progress(self, request, pk=None):
        """Update task progress"""
        task = self.get_object()
        progress = request.data.get('progress', 0)
        
        task.progress = max(0, min(100, int(progress)))
        task.save(update_fields=['progress'])
        
        return Response({
            'success': True,
            'progress': task.progress,
        })
    
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        """Mark task as completed"""
        task = self.get_object()
        task.status = 'completed'
        task.progress = 100
        task.completed_at = timezone.now()
        task.save()
        
        ActivityLog.objects.create(
            user=request.user,
            action='Task Completed',
            entity='Task',
            entity_id=str(task.id),
        )
        
        return Response({
            'success': True,
            'task': TaskSerializer(task).data,
        })


class KPIMetricViewSet(viewsets.ModelViewSet):
    """
    KPI metric management endpoint
    """
    queryset = KPIMetric.objects.select_related('employee').all()
    serializer_class = KPIMetricSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['employee', 'period', 'category']
    search_fields = ['metric_name']
    ordering_fields = ['period', 'score']
    ordering = ['-period']
    
    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        
        # Admins see all
        if user.is_admin():
            return qs
        
        # Employees see only their own
        if user.is_employee():
            return qs.filter(employee__user=user)
        
        return qs.none()
    
    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]
    
    @action(detail=False, methods=['get'])
    def employee_summary(self, request):
        """Get KPI summary for all employees in a period"""
        period = request.query_params.get('period')
        
        if not period:
            return Response({'error': 'Period parameter required'}, status=status.HTTP_400_BAD_REQUEST)
        
        kpis = KPIMetric.objects.filter(period=period)
        
        summary = kpis.values('employee__full_name').annotate(
            avg_score=Avg('score'),
            metric_count=Count('id')
        ).order_by('-avg_score')
        
        return Response(list(summary))


class AttendanceViewSet(viewsets.ModelViewSet):
    """
    Attendance management endpoint
    """
    queryset = Attendance.objects.select_related('employee').all()
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['employee', 'status', 'date']
    ordering_fields = ['date', 'employee']
    ordering = ['-date']
    
    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        
        # Admins see all
        if user.is_admin():
            return qs
        
        # Employees see only their own
        if user.is_employee():
            return qs.filter(employee__user=user)
        
        return qs.none()
    
    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Get attendance summary for a period"""
        from datetime import datetime, timedelta
        
        days = int(request.query_params.get('days', 30))
        start_date = timezone.now().date() - timedelta(days=days)
        
        attendance = Attendance.objects.filter(date__gte=start_date)
        
        summary = attendance.values('employee__full_name').annotate(
            total=Count('id'),
            present=Count('id', filter=Q(status__in=['present', 'wfh', 'half_day'])),
            absent=Count('id', filter=Q(status='absent')),
            rate=Count('id', filter=Q(status__in=['present', 'wfh', 'half_day'])) * 100.0 / Count('id')
        ).order_by('-rate')
        
        return Response(list(summary))


class FeedbackViewSet(viewsets.ModelViewSet):
    """
    Feedback management endpoint
    """
    queryset = Feedback.objects.select_related('from_user', 'project').all()
    serializer_class = FeedbackSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['feedback_type', 'sentiment', 'project']
    search_fields = ['subject', 'message']
    ordering_fields = ['created_at', 'rating', 'sentiment_score']
    ordering = ['-created_at']
    
    def create(self, request, *args, **kwargs):
        """Submit feedback and analyze sentiment"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        feedback = serializer.save(from_user=request.user)
        
        # Analyze sentiment
        try:
            from ai_engine.sentiment import SentimentAnalyzer
            analyzer = SentimentAnalyzer()
            result = analyzer.analyze(feedback.message)
            
            feedback.sentiment = result['label']
            feedback.sentiment_score = result['score']
            feedback.save(update_fields=['sentiment', 'sentiment_score'])
        except Exception as e:
            print(f"Sentiment analysis error: {str(e)}")
        
        ActivityLog.objects.create(
            user=request.user,
            action='Feedback Submitted',
            entity='Feedback',
            entity_id=str(feedback.id),
        )
        
        return Response(
            FeedbackSerializer(feedback).data,
            status=status.HTTP_201_CREATED
        )
    
    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Get feedback summary by sentiment"""
        feedback = Feedback.objects.all()
        
        if not self.request.user.is_admin():
            feedback = feedback.filter(project__in=self.request.user.projects.all())
        
        summary = {
            'total': feedback.count(),
            'positive': feedback.filter(sentiment='positive').count(),
            'neutral': feedback.filter(sentiment='neutral').count(),
            'negative': feedback.filter(sentiment='negative').count(),
            'avg_rating': feedback.aggregate(Avg('rating'))['rating__avg'] or 0,
        }
        
        return Response(summary)


class MilestoneViewSet(viewsets.ModelViewSet):
    """
    Milestone management endpoint
    """
    queryset = Milestone.objects.select_related('project').all()
    serializer_class = MilestoneSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['project', 'status']
    ordering_fields = ['due_date', 'status']
    ordering = ['due_date']
    
    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        
        if user.is_admin():
            return qs
        
        if user.is_employee():
            return qs.filter(project__members__user=user)
        
        if user.is_stakeholder():
            return qs.filter(project__client__user=user)
        
        return qs.none()
