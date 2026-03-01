from django.urls import path
from .views import PublicBusinessView , MyBusinessView

urlpatterns = [
    path("public/business/<slug:slug>/", PublicBusinessView.as_view()),
    path("my-business/", MyBusinessView.as_view()),
]