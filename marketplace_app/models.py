from django.db import models

from django.contrib.auth.models import User

from auth_app.models import Profile

# Create your models here.


class Offer(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    min_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    min_delivery_time = models.IntegerField()
    image = models.FileField(upload_to="offer_images/", null=True, blank=True)

    def __str__(self):
        return self.title


class OfferDetail(models.Model):
    offer = models.ForeignKey(Offer, related_name="details", on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    revisions = models.IntegerField()
    delivery_time_in_days = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    features = models.JSONField()

    def __str__(self):
        return f"Detail for {self.offer.title}"


class Order(models.Model):
    customer_user = models.ForeignKey(
        Profile, related_name="orders", on_delete=models.CASCADE
    )
    business_user = models.ForeignKey(
        Profile, related_name="sales", on_delete=models.CASCADE
    )
    title = models.CharField(max_length=255)
    revisions = models.IntegerField()
    delivery_time_in_days = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    features = models.JSONField()
    offer_type = models.CharField(
        max_length=20,
        choices=[("basic", "Basic"), ("standard", "Standard"), ("premium", "Premium")],
        default="basic",
    )
    status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "Pending"),
            ("in_progress", "In Progress"),
            ("completed", "Completed"),
        ],
        default="pending",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Review(models.Model):
    business_user = models.ForeignKey(
        Profile, related_name="reviews", on_delete=models.CASCADE
    )
    reviewer = models.ForeignKey(
        Profile, related_name="given_reviews", on_delete=models.CASCADE
    )
    rating = models.IntegerField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
