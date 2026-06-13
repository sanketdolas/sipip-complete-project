"""
Accounts URLs
Authentication and user management routing
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create router for viewsets
router = DefaultRouter()
router.register(r'users', views.UserViewSet, basename='user')
router.register(r'employees', views.EmployeeViewSet, basename='employee')
router.register(r'stakeholders', views.StakeholderViewSet, basename='stakeholder')

app_name = 'accounts'

urlpatterns = [
    # Authentication endpoints
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('reset-password/', views.reset_password_view, name='reset_password'),
    
    # Profile endpoints
    path('me/', views.me_view, name='me'),
    path('change-password/', views.change_password_view, name='change_password'),
    
    # Router URLs
    path('', include(router.urls)),
]
