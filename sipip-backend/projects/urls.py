"""
Projects URLs
Project, task, KPI, attendance, feedback routing
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'projects', views.ProjectViewSet, basename='project')
router.register(r'tasks', views.TaskViewSet, basename='task')
router.register(r'kpi-metrics', views.KPIMetricViewSet, basename='kpi-metric')
router.register(r'attendance', views.AttendanceViewSet, basename='attendance')
router.register(r'feedback', views.FeedbackViewSet, basename='feedback')
router.register(r'milestones', views.MilestoneViewSet, basename='milestone')

app_name = 'projects'

urlpatterns = [
    path('', include(router.urls)),
]
