from django.db import models
from django.contrib.auth.models import User


class Item(models.Model):
    STATUS_CHOICES = [
        ("Lost", "Lost Item"),
        ("Found", "Found Item"),
    ]
    reported_by = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    null=True,
    blank=True
)
    item_name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    photo = models.ImageField(upload_to="items/", blank=True, null=True)
    resolution_status = models.CharField(max_length=20, default="Open")
    date_reported = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.item_name