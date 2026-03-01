import uuid
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema
from django.shortcuts import get_object_or_404
from apps.orders.models import Order
from .models import Payment
from .serializers import PaymentCreateSerializer, PaymentResponseSerializer


class CreatePaymentView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        request=PaymentCreateSerializer,
        responses=PaymentResponseSerializer
    )
    def post(self, request):
        serializer = PaymentCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        order = get_object_or_404(
            Order,
            id=serializer.validated_data["order_id"],
            business=request.business
        )

        if hasattr(order, "payment"):
            return Response({"detail": "Payment already exists"}, status=400)

        payment = Payment.objects.create(
            order=order,
            method=serializer.validated_data["method"],
            status="paid" if serializer.validated_data["method"] == "cash" else "pending",
            transaction_id=str(uuid.uuid4()) if serializer.validated_data["method"] == "online" else None
        )

        # If cash → mark order completed
        if payment.status == "paid":
            order.status = "completed"
            order.save()

        return Response({
            "payment_id": payment.id,
            "status": payment.status
        })