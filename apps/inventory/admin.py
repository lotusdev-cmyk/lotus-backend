from django.contrib import admin
from .models import Ingredient, InventoryStock, MenuItemIngredient

admin.site.register(Ingredient)
admin.site.register(InventoryStock)
admin.site.register(MenuItemIngredient)