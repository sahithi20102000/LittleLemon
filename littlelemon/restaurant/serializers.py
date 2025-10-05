from rest_framework import serializers
from .models import MenuItem, Booking

class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = ['id', 'title', 'price', 'inventory']

class BookingSerializer(serializers.ModelSerializer):
    menu_items = serializers.PrimaryKeyRelatedField(
        many=True, queryset=MenuItem.objects.all()
    )

    class Meta:
        model = Booking
        fields = ['id', 'menu_items', 'booking_date', 'number_of_people', 'created_by']
        read_only_fields = ['created_by']  # <-- important

