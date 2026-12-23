from django.contrib import admin

from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["id", "customer_name", "item_count", "status"]

    def customer_name(self, obj):
        return obj.customer.name

    def item_count(self, obj):
        return obj.items.count()
