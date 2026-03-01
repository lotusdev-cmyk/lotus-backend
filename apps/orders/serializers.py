from rest_framework import serializers
from apps.menu.models import MenuItem


class OrderItemInputSerializer(serializers.Serializer):
    menu_item_id = serializers.UUIDField()
    quantity = serializers.IntegerField()


class CreateOrderSerializer(serializers.Serializer):
    items = OrderItemInputSerializer(many=True)