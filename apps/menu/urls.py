from django.urls import path
from .views import CreateCategoryView, CreateMenuItemView, PublicMenuView

urlpatterns = [
    path("menu/category/create/", CreateCategoryView.as_view()),
    path("menu/item/create/", CreateMenuItemView.as_view()),
    path("public/menu/<slug:slug>/", PublicMenuView.as_view()),
]