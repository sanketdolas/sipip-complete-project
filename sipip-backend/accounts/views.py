"""
Accounts Views
Authentication, user management, and profile endpoints
"""
from rest_framework import viewsets, status, generics
from rest_framework.decorators import api_view, action, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import InvalidToken
from django.contrib.auth import authenticate
from django.utils.crypto import get_random_string
from django.core.mail import send_mail
from django.conf import settings
from django.db import transaction
from django.utils import timezone
import logging

from .models import User, Employee, Stakeholder
from .serializers import (
    UserSerializer, UserDetailSerializer, RegisterSerializer, 
    EmployeeSerializer, EmployeeListSerializer, StakeholderSerializer, 
    StakeholderListSerializer, ChangePasswordSerializer,
    ForgotPasswordSerializer, ResetPasswordSerializer
)
from .permissions import IsAdmin, IsAdminOrSelf
from analytics.models import ActivityLog

logger = logging.getLogger(__name__)


# ─────────────────────────────────────────────────────
# AUTHENTICATION ENDPOINTS
# ─────────────────────────────────────────────────────

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    """
    User login endpoint
    Returns: JWT access and refresh tokens
    """
    email = request.data.get('email', '').lower().strip()
    password = request.data.get('password', '')
    
    if not email or not password:
        return Response(
            {'error': 'Email and password are required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Authenticate user
    user = authenticate(request, email=email, password=password)
    
    if not user:
        logger.warning(f'Failed login attempt for {email}')
        return Response(
            {'error': 'Invalid email or password'},
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    if not user.is_active:
        logger.warning(f'Login attempt with inactive account: {email}')
        return Response(
            {'error': 'Account is deactivated'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    # Update last login
    user.last_login = timezone.now()
    user.save(update_fields=['last_login'])
    
    # Log activity
    ActivityLog.objects.create(
        user=user,
        action='User Login',
        entity='User',
        entity_id=user.id,
        ip_address=get_client_ip(request),
    )
    
    # Generate tokens
    refresh = RefreshToken.for_user(user)
    
    return Response({
        'success': True,
        'message': 'Login successful',
        'access': str(refresh.access_token),
        'refresh': str(refresh),
        'user': UserDetailSerializer(user).data,
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    """
    User registration endpoint
    Creates new user account (employee or stakeholder role only)
    """
    serializer = RegisterSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        with transaction.atomic():
            user = serializer.save()
            
            # Log activity
            ActivityLog.objects.create(
                user=user,
                action='User Registration',
                entity='User',
                entity_id=user.id,
                ip_address=get_client_ip(request),
            )
            
            # Send verification email (optional)
            send_verification_email(user)
            
            refresh = RefreshToken.for_user(user)
            
            return Response({
                'success': True,
                'message': 'Registration successful. Please check your email for verification.',
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': UserDetailSerializer(user).data,
            }, status=status.HTTP_201_CREATED)
    
    except Exception as e:
        logger.error(f'Registration error: {str(e)}')
        return Response(
            {'error': 'Registration failed. Please try again.'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    """
    User logout endpoint
    Blacklists the refresh token
    """
    try:
        refresh_token = request.data.get('refresh')
        if refresh_token:
            token = RefreshToken(refresh_token)
            token.blacklist()
        
        # Log activity
        ActivityLog.objects.create(
            user=request.user,
            action='User Logout',
            entity='User',
            entity_id=request.user.id,
            ip_address=get_client_ip(request),
        )
        
        return Response({
            'success': True,
            'message': 'Logged out successfully'
        }, status=status.HTTP_200_OK)
    
    except InvalidToken:
        return Response(
            {'error': 'Invalid token'},
            status=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        logger.error(f'Logout error: {str(e)}')
        return Response(
            {'error': 'Logout failed'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['POST'])
@permission_classes([AllowAny])
def forgot_password_view(request):
    """
    Forgot password endpoint
    Sends password reset link to user email
    """
    serializer = ForgotPasswordSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        user = User.objects.get(email=serializer.validated_data['email'])
        
        # Generate reset token
        reset_token = get_random_string(64)
        
        # TODO: Store token in database with expiry
        # For now, we'll just send an email with instructions
        
        reset_url = f"{settings.FRONTEND_URL}/reset-password/{reset_token}"
        
        send_mail(
            subject='SIPIP Portal — Password Reset Request',
            message=f'Click the link to reset your password:\n\n{reset_url}\n\nLink expires in 1 hour.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=False,
        )
        
        logger.info(f'Password reset email sent to {user.email}')
    
    except User.DoesNotExist:
        # Don't reveal if email exists (security best practice)
        pass
    
    return Response({
        'success': True,
        'message': 'If the email exists, a password reset link has been sent.',
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([AllowAny])
def reset_password_view(request):
    """
    Reset password endpoint
    Updates password with valid reset token
    """
    serializer = ResetPasswordSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        # TODO: Validate token from database
        # For now, we'll accept any token (implement properly in production)
        
        # In production, validate token and get user from it
        # token = PasswordResetToken.objects.get(
        #     token=serializer.validated_data['token'],
        #     is_used=False
        # )
        # user = token.user
        
        return Response(
            {'error': 'Password reset not implemented yet'},
            status=status.HTTP_501_NOT_IMPLEMENTED
        )
    
    except Exception as e:
        logger.error(f'Password reset error: {str(e)}')
        return Response(
            {'error': 'Invalid or expired reset link'},
            status=status.HTTP_400_BAD_REQUEST
        )


# ─────────────────────────────────────────────────────
# USER PROFILE ENDPOINTS
# ─────────────────────────────────────────────────────

@api_view(['GET', 'PUT'])
@permission_classes([IsAuthenticated])
def me_view(request):
    """
    Get or update current user profile
    """
    if request.method == 'GET':
        serializer = UserDetailSerializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success': True,
                'message': 'Profile updated successfully',
                'user': UserDetailSerializer(request.user).data,
            }, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password_view(request):
    """
    Change user password
    """
    serializer = ChangePasswordSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    user = request.user
    
    # Check old password
    if not user.check_password(serializer.validated_data['old_password']):
        return Response(
            {'error': 'Old password is incorrect'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Set new password
    user.set_password(serializer.validated_data['new_password'])
    user.save()
    
    # Log activity
    ActivityLog.objects.create(
        user=user,
        action='Password Changed',
        entity='User',
        entity_id=user.id,
    )
    
    return Response({
        'success': True,
        'message': 'Password changed successfully',
    }, status=status.HTTP_200_OK)


# ─────────────────────────────────────────────────────
# USER MANAGEMENT VIEWSETS
# ─────────────────────────────────────────────────────

class UserViewSet(viewsets.ModelViewSet):
    """
    Admin-only endpoint for user management
    """
    queryset = User.objects.select_related('employee', 'stakeholder').all()
    serializer_class = UserDetailSerializer
    permission_classes = [IsAuthenticated, IsAdmin]
    filterset_fields = ['role', 'is_active', 'is_verified']
    search_fields = ['email', 'first_name', 'last_name']
    ordering_fields = ['email', 'date_joined', 'last_login']
    ordering = ['-date_joined']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return UserSerializer
        return UserDetailSerializer
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated, IsAdmin])
    def activate(self, request, pk=None):
        user = self.get_object()
        user.is_active = True
        user.save()
        
        ActivityLog.objects.create(
            user=request.user,
            action='User Activated',
            entity='User',
            entity_id=user.id,
        )
        
        return Response({'success': True, 'message': 'User activated'})
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated, IsAdmin])
    def deactivate(self, request, pk=None):
        user = self.get_object()
        user.is_active = False
        user.save()
        
        ActivityLog.objects.create(
            user=request.user,
            action='User Deactivated',
            entity='User',
            entity_id=user.id,
        )
        
        return Response({'success': True, 'message': 'User deactivated'})


class EmployeeViewSet(viewsets.ModelViewSet):
    """
    Employee management endpoint
    Accessible by admin and employees themselves
    """
    queryset = Employee.objects.select_related('user', 'manager').all()
    permission_classes = [IsAuthenticated]
    filterset_fields = ['department', 'manager']
    search_fields = ['user__first_name', 'user__last_name', 'employee_id', 'department']
    ordering_fields = ['user__first_name', 'join_date', 'current_kpi_score']
    ordering = ['user__first_name']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return EmployeeListSerializer
        return EmployeeSerializer
    
    def get_queryset(self):
        # Non-admins can only view themselves
        if not self.request.user.is_admin():
            return Employee.objects.filter(user=self.request.user)
        return super().get_queryset()
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]


class StakeholderViewSet(viewsets.ModelViewSet):
    """
    Stakeholder management endpoint
    Accessible by admin and stakeholders themselves
    """
    queryset = Stakeholder.objects.select_related('user').all()
    permission_classes = [IsAuthenticated]
    filterset_fields = ['industry']
    search_fields = ['company_name', 'contact_name', 'user__email']
    ordering_fields = ['company_name', 'created_at']
    ordering = ['company_name']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return StakeholderListSerializer
        return StakeholderSerializer
    
    def get_queryset(self):
        # Non-admins can only view themselves
        if not self.request.user.is_admin():
            return Stakeholder.objects.filter(user=self.request.user)
        return super().get_queryset()
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]


# ─────────────────────────────────────────────────────
# UTILITY FUNCTIONS
# ─────────────────────────────────────────────────────

def get_client_ip(request):
    """Extract client IP from request"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


def send_verification_email(user):
    """Send verification email to new user"""
    try:
        verification_link = f"{settings.FRONTEND_URL}/verify-email/{user.id}"
        
        send_mail(
            subject='SIPIP Portal — Email Verification',
            message=f'Click the link to verify your email:\n\n{verification_link}',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=True,
        )
    except Exception as e:
        logger.error(f'Error sending verification email: {str(e)}')
