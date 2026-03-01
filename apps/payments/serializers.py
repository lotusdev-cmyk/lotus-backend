from rest_framework import serializers


class PaymentCreateSerializer(serializers.Serializer):
    order_id = serializers.UUIDField()
    method = serializers.ChoiceField(choices=["cash", "online"])


class PaymentResponseSerializer(serializers.Serializer):
    payment_id = serializers.UUIDField()
    status = serializers.CharField()