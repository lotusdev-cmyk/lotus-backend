from rest_framework import serializers
from drf_spectacular.utils import extend_schema



class OverviewResponseSerializer(serializers.Serializer):
    total_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)
    total_orders = serializers.IntegerField()


class TopProductSerializer(serializers.Serializer):
    menu_item__name = serializers.CharField()
    total_sold = serializers.IntegerField()


class DailyRevenueSerializer(serializers.Serializer):
    date = serializers.DateField()
    total = serializers.DecimalField(max_digits=12, decimal_places=2)