from django.db import transaction
from django.db.models import Sum
from apps.inventory.models import InventoryStock, MenuItemIngredient
from .models import Order, OrderItem


class OrderService:

    @staticmethod
    @transaction.atomic
    def create_order(business, customer, items_data):

        order = Order.objects.create(
            business=business,
            customer=customer
        )

        total_amount = 0

        for item_data in items_data:
            menu_item = item_data["menu_item"]
            quantity = item_data["quantity"]

            # Validate stock
            OrderService._validate_and_deduct_stock(menu_item, quantity)

            OrderItem.objects.create(
                order=order,
                menu_item=menu_item,
                quantity=quantity,
                price=menu_item.price
            )

            total_amount += menu_item.price * quantity

        order.total_amount = total_amount
        order.save()

        return order

    @staticmethod
    def _validate_and_deduct_stock(menu_item, quantity):

        recipe_items = MenuItemIngredient.objects.filter(menu_item=menu_item)

        for recipe in recipe_items:
            required_qty = recipe.quantity_required * quantity

            available = InventoryStock.objects.filter(
                ingredient=recipe.ingredient
            ).aggregate(total=Sum("quantity"))["total"] or 0

            if available < required_qty:
                raise Exception(f"Insufficient stock for {recipe.ingredient.name}")

            # Deduct stock FIFO style
            stocks = InventoryStock.objects.filter(
                ingredient=recipe.ingredient
            ).order_by("created_at")

            remaining = required_qty

            for stock in stocks:
                if remaining <= 0:
                    break

                if stock.quantity >= remaining:
                    stock.quantity -= remaining
                    stock.save()
                    remaining = 0
                else:
                    remaining -= stock.quantity
                    stock.quantity = 0
                    stock.save()