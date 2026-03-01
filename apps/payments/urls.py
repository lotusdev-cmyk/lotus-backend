from django.urls import path
from .views import CreatePaymentView

urlpatterns = [
    path("payment/create/", CreatePaymentView.as_view()),
]