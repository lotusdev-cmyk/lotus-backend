from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from drf_spectacular.utils import extend_schema
from .decorators import require_permission
from .models import MenuCategory, MenuItem
from .serializers import MenuCategorySerializer, MenuItemSerializer


# --------------------------
# Create Category
# --------------------------

from drf_spectacular.utils import extend_schema


class CreateCategoryView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        request=MenuCategorySerializer,
        responses=MenuCategorySerializer
    )
    @require_permission("can_create_menu")
    def post(self, request):
        serializer = MenuCategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(business=request.business)
        return Response(serializer.data)
# --------------------------
# Create Menu Item
# --------------------------

class CreateMenuItemView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        request=MenuItemSerializer,
        responses=MenuItemSerializer
    )
    @require_permission("can_create_menu")
    def post(self, request):
        serializer = MenuItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(business=request.business)
        return Response(serializer.data)

# --------------------------
# Public Menu API
# --------------------------

class PublicMenuView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        responses=MenuItemSerializer(many=True)
    )
    def get(self, request, slug):
        categories = MenuCategory.objects.filter(
            business__slug=slug,
            is_active=True
        )

        data = []

        for category in categories:
            items = MenuItem.objects.filter(
                category=category,
                is_available=True
            )

            data.append({
                "category": category.name,
                "items": MenuItemSerializer(items, many=True).data
            })

        return Response(data)