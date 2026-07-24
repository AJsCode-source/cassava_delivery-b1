from django.db import models


class Product(models.Model):
    UNIT_BAG = 'bag'
    UNIT_KG = 'kg'
    UNIT_TUBER = 'tuber'
    UNIT_CHOICES = [
        (UNIT_BAG, 'per 50kg bag'),
        (UNIT_KG, 'per kg'),
        (UNIT_TUBER, 'per tuber bundle'),
    ]

    name = models.CharField(max_length=120)
    variety = models.CharField(max_length=120, blank=True, help_text="e.g. TME 419, Yellow Root")
    description = models.TextField(blank=True)
    unit = models.CharField(max_length=10, choices=UNIT_CHOICES, default=UNIT_BAG)
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Price in Naira per unit")
    min_order_qty = models.PositiveIntegerField(default=1, help_text="Smallest bookable quantity")
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.get_unit_display()})"
