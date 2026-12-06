from rest_framework.permissions import BasePermission

class IsYou(BasePermission):

    def has_object_permission(self, request, view, obj):
        return request.user == obj.enrollment.created_by