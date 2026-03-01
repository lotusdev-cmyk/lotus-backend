from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema
from django.shortcuts import get_object_or_404
from apps.menu.models import MenuItem
from .services import OrderService
from .serializers import CreateOrderSerializer
from drf_spectacular.utils import extend_schema
from rest_framework import serializers


# Define response serializer
class OrderResponseSerializer(serializers.Serializer):
    order_id = serializers.UUIDField()
    total_amount = serializers.DecimalField(max_digits=10, decimal_places=2)


class CreateOrderView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        request=CreateOrderSerializer,
        responses=OrderResponseSerializer
    )
    def post(self, request):
        serializer = CreateOrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        items_data = []

        for item in serializer.validated_data["items"]:
            menu_item = get_object_or_404(
                MenuItem,
                id=item["menu_item_id"],
                business=request.business
            )

            items_data.append({
                "menu_item": menu_item,
                "quantity": item["quantity"]
            })

        order = OrderService.create_order(
            business=request.business,
            customer=request.user,
            items_data=items_data
        )

        return Response({
            "order_id": order.id,
            "total_amount": order.total_amount
        })