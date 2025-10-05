from django.db import models
from django.contrib.auth import get_user_model

# Menu item model
class MenuItem(models.Model):
    title = models.CharField(max_length=120)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    inventory = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} : {self.price}"


# Booking model
class Booking(models.Model):
    created_by = models.ForeignKey(
        get_user_model(),
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )
    menu_items = models.ManyToManyField(MenuItem, blank=True)
    booking_date = models.DateTimeField()  # date + time combined
    number_of_people = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking by {self.created_by} on {self.booking_date}"
