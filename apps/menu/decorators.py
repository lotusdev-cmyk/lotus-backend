from rest_framework.response import Response
from apps.businesses.models import BusinessUser


def require_permission(permission_code):
    def decorator(view_func):
        def wrapper(self, request, *args, **kwargs):

            if not request.business:
                return Response({"error": "Business context missing"}, status=403)

            business_user = BusinessUser.objects.filter(
                user=request.user,
                business=request.business,
                is_active=True
            ).select_related("role").first()

            if not business_user or not business_user.role:
                return Response({"error": "No role assigned"}, status=403)

            if not business_user.role.permissions.filter(code=permission_code).exists():
                return Response({"error": "Permission denied"}, status=403)

            return view_func(self, request, *args, **kwargs)

        return wrapper
    return decorator