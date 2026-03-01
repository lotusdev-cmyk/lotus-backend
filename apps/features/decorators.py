from rest_framework.response import Response
from apps.features.models import BusinessFeature


def require_feature(feature_code):
    def decorator(view_func):
        def wrapper(self, request, *args, **kwargs):

            if not request.business:
                return Response({"error": "Business context missing"}, status=403)

            feature = BusinessFeature.objects.filter(
                business=request.business,
                feature__code=feature_code,
                is_enabled=True
            ).exists()

            if not feature:
                return Response({"error": f"Feature '{feature_code}' not enabled"}, status=403)

            return view_func(self, request, *args, **kwargs)

        return wrapper
    return decorator