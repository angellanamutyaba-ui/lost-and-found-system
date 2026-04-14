# lostfound/models.py
from django.db import models
from django.contrib.auth.models import User

CATEGORY_CHOICES = [
    ('lost', 'Lost'),
    ('found', 'Found'),
]

STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('claimed', 'Claimed'),
]

class Item(models.Model):
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='items/', blank=True, null=True)
    reported_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='items')
    date_reported = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.category})"
    from django.db import models

class Item(models.Model):
    STATUS_CHOICES = (
        ('Lost', 'Lost'),
        ('Found', 'Found'),
    )

    name = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    location = models.CharField(max_length=200)
    image = models.ImageField(upload_to='items/', blank=True, null=True)
    date_posted = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name