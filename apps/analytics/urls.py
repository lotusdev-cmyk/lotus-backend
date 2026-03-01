from django.urls import path
from .views import AnalyticsOverviewView, TopProductsView, DailyRevenueView

urlpatterns = [
    path("analytics/overview/", AnalyticsOverviewView.as_view()),
    path("analytics/top-products/", TopProductsView.as_view()),
    path("analytics/daily-revenue/", DailyRevenueView.as_view()),
]