from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum, Count
from django.db.models.functions import TruncDate
from drf_spectacular.utils import extend_schema
from apps.orders.models import Order, OrderItem
from ..features.decorators import require_feature

class AnalyticsOverviewView(APIView):
    permission_classes = [IsAuthenticated]
    @extend_schema(
        responses={ "200": {
            "type": "object",
            "properties": {
                "total_revenue": {"type": "number"},
                "total_orders": {"type": "integer"}
            }
        }}
    )
    def get(self, request):
        business = request.business

        total_revenue = Order.objects.filter(
            business=business
        ).aggregate(total=Sum("total_amount"))["total"] or 0

        total_orders = Order.objects.filter(
            business=business
        ).count()

        return Response({
            "total_revenue": total_revenue,
            "total_orders": total_orders
        })


class TopProductsView(APIView):
    permission_classes = [IsAuthenticated]
    @extend_schema(
        responses={ "200": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "menu_item__name": {"type": "string"},
                    "total_sold": {"type": "integer"}
                }
            }
        }}
    )
    def get(self, request):
        business = request.business

        top_products = (
            OrderItem.objects
            .filter(order__business=business)
            .values("menu_item__name")
            .annotate(total_sold=Sum("quantity"))
            .order_by("-total_sold")[:5]
        )

        return Response(list(top_products))


class DailyRevenueView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        responses={ "200": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "date": {"type": "string", "format": "date"},
                    "total": {"type": "number"}
                }
            }
        }}
    )   
    def get(self, request):
        business = request.business

        daily_data = (
            Order.objects
            .filter(business=business)
            .annotate(date=TruncDate("created_at"))
            .values("date")
            .annotate(total=Sum("total_amount"))
            .order_by("date")
        )

        return Response(list(daily_data))