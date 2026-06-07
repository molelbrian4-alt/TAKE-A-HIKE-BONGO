from django.db import models
from django.utils import timezone

class Customer(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Verified', 'Verified'),
        ('Cancelled', 'Cancelled'),
    ]

    # Personal Information
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    
    # Tour Details
    current_location = models.CharField(max_length=255, help_text="Where the customer is currently located", default="Unknown")
    destination = models.CharField(max_length=255, help_text="Where the customer wants to go", default="Unknown")
    number_of_people = models.IntegerField(default=1)
    booking_date = models.DateField(default=timezone.now)
    booking_time = models.TimeField(default="10:00")
    
    # Status & Notes
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    notes = models.TextField(blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.destination}"
