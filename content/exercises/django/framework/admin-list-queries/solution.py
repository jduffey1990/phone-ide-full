from django.contrib import admin
from django.db.models import Count

from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["id", "customer_name", "item_count", "status"]
    list_select_related = ["customer"]

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(_item_count=Count("items"))

    @admin.display(description="Customer", ordering="customer__name")
    def customer_name(self, obj):
        return obj.customer.name

    @admin.display(description="Items", ordering="_item_count")
    def item_count(self, obj):
        return obj._item_count
