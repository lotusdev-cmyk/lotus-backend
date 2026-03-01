from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from datetime import timedelta
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User, OTP, DeviceSession
from .serializers import SendOTPSerializer, VerifyOTPSerializer
from drf_spectacular.utils import extend_schema

# ===========================
# Send OTP
# ===========================
class SendOTPView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        request=SendOTPSerializer,
        responses={200: dict},
        description="Send OTP to user email"
    )
    def post(self, request):
        serializer = SendOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"]

        user, created = User.objects.get_or_create(email=email)

        otp_code = OTP.generate_otp()

        OTP.objects.create(
            user=user,
            otp=otp_code,
            expires_at=timezone.now() + timedelta(minutes=5)
        )

        print("OTP:", otp_code)

        return Response({"message": "OTP sent"})

# ===========================
# Verify OTP
# ===========================

class VerifyOTPView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        request=VerifyOTPSerializer,
        responses={200: dict},
        description="Verify OTP for user email"
    )
    def post(self, request):
        serializer = VerifyOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"]
        otp_code = serializer.validated_data["otp"]

        try:
            user = User.objects.get(email=email)
            otp = OTP.objects.filter(
                user=user,
                otp=otp_code,
                is_used=False
            ).latest("created_at")

        except:
            return Response({"error": "Invalid OTP"}, status=400)

        if otp.is_expired():
            return Response({"error": "OTP expired"}, status=400)

        otp.is_used = True
        otp.save()

        user.is_verified = True
        user.save()

        refresh = RefreshToken.for_user(user)

        DeviceSession.objects.create(
            user=user,
            refresh_token=str(refresh),
            expires_at=timezone.now() + timedelta(days=30)
        )

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        })