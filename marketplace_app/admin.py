from django.contrib import admin

# Register your models here.
from .models import Offer, OfferDetail


@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "min_price",
        "created_at",
        "updated_at",
    )
    search_fields = ("title",)
    list_filter = ("created_at", "updated_at")


@admin.register(OfferDetail)
class OfferDetailAdmin(admin.ModelAdmin):
    list_display = ("offer", "title", "price", "delivery_time_in_days")
    search_fields = ("title",)
    list_filter = ("offer",)
