from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsTeacherOrAdminForWrite(BasePermission):
    message = 'Only teacher or admin can modify this resource.'

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user and request.user.is_authenticated
        return request.user and request.user.is_authenticated and request.user.role in ['teacher', 'admin']


class IsTeacherOrAdminCreateOnly(BasePermission):
    message = 'Only teacher or admin can create this resource.'

    def has_permission(self, request, view):
        if request.method == 'GET':
            return request.user and request.user.is_authenticated
        return request.user and request.user.is_authenticated and request.user.role in ['teacher', 'admin']
