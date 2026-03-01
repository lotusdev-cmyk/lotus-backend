from django.urls import path
from .views import CreateOrderView

urlpatterns = [
    path("order/create/", CreateOrderView.as_view()),
]