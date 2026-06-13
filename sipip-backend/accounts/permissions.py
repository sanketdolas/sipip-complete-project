"""
Custom Permissions for Role-Based Access Control
"""
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdmin(BasePermission):
    """Permission to allow only admin users"""
    message = 'Only administrators can access this resource.'
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_admin()


class IsAdminOrReadOnly(BasePermission):
    """Admin can write, everyone authenticated can read"""
    message = 'Only administrators can modify this resource.'
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return request.user.is_admin()


class IsEmployee(BasePermission):
    """Permission to allow only employees"""
    message = 'Only employees can access this resource.'
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_employee()


class IsStakeholder(BasePermission):
    """Permission to allow only stakeholders"""
    message = 'Only stakeholders can access this resource.'
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_stakeholder()


class IsAdminOrSelf(BasePermission):
    """Admin can access anything, users can access only their own data"""
    message = 'You can only access your own data.'
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        if isinstance(obj, object) and hasattr(obj, 'user'):
            return request.user.is_admin() or request.user == obj.user
        return request.user.is_admin() or request.user == obj


class IsAdminOrEmployee(BasePermission):
    """Admin and employees, not stakeholders"""
    message = 'Only admins and employees can access this resource.'
    
    def has_permission(self, request, view):
        return (request.user and request.user.is_authenticated and 
                (request.user.is_admin() or request.user.is_employee()))


class IsAdminOrAssignee(BasePermission):
    """Admin can access anything, employees can only access their assigned tasks"""
    message = 'You can only access tasks assigned to you.'
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        if request.user.is_admin():
            return True
        
        # Check if user is the assignee (for Task objects)
        if hasattr(obj, 'assignee') and hasattr(obj.assignee, 'user'):
            return request.user == obj.assignee.user
        
        return False


class IsProjectMember(BasePermission):
    """Only members of a project can access its data"""
    message = 'You are not a member of this project.'
    
    def has_object_permission(self, request, view, obj):
        if request.user.is_admin():
            return True
        
        # Check if user is part of the project
        if hasattr(obj, 'members'):
            return obj.members.filter(user=request.user).exists()
        
        # Check if user is the manager
        if hasattr(obj, 'manager') and hasattr(obj.manager, 'user'):
            return request.user == obj.manager.user
        
        return False


class CanViewProjectAnalytics(BasePermission):
    """Admin, project manager, or stakeholder can view project analytics"""
    message = 'You do not have permission to view this analytics.'
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        if request.user.is_admin():
            return True
        
        # Manager of the project
        if hasattr(obj, 'manager') and hasattr(obj.manager, 'user'):
            if request.user == obj.manager.user:
                return True
        
        # Project members
        if hasattr(obj, 'members'):
            if obj.members.filter(user=request.user).exists():
                return True
        
        # Client/Stakeholder
        if hasattr(obj, 'client') and hasattr(obj.client, 'user'):
            if request.user == obj.client.user:
                return True
        
        return False


class IsOwnerOrAdmin(BasePermission):
    """User can only modify their own objects, admins can modify anything"""
    message = 'You do not have permission to modify this object.'
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        if request.user.is_admin():
            return True
        
        if hasattr(obj, 'user'):
            return obj.user == request.user
        
        if hasattr(obj, 'created_by'):
            return obj.created_by == request.user
        
        return False
