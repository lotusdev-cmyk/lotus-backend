from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema
from .models import Business
from .serializers import PublicBusinessSerializer


class PublicBusinessView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        responses=PublicBusinessSerializer,
        description="Get public business data using slug"
    )
    def get(self, request, slug):
        business = get_object_or_404(
            Business.objects.prefetch_related("branches"),
            slug=slug,
            is_active=True
        )

        serializer = PublicBusinessSerializer(business)
        return Response(serializer.data)
    

from rest_framework.permissions import IsAuthenticated


class MyBusinessView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        responses={
            200: {
                "business_id": "string",
                "business_name": "string"
            },
            403: {
                "error": "string"
            }
        },
        description="Get the authenticated user's business data"
    )
    def get(self, request):
        if not request.business:
            return Response({"error": "No business assigned"}, status=403)

        return Response({
            "business_id": str(request.business.id),
            "business_name": request.business.name
        })    