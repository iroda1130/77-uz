
from django.db import models
from django.conf import settings
from catalog.models import Product
class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending','Pending'
        PAID = 'paid','Paid'
        CANCELED = 'canceled','Canceled'
    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='orders')
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def recalc_total(self):
        self.total = sum(item.subtotal for item in self.items.all())
        self.save(update_fields=['total'])
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    @property
    def subtotal(self):
        return self.price * self.quantity
