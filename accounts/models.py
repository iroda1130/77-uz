
from django.contrib.auth.models import AbstractUser
from django.db import models
class User(AbstractUser):
    class Roles(models.TextChoices):
        SUPERADMIN = 'superadmin','Super Admin'
        ADMIN = 'admin','Admin'
        SELLER = 'seller','Seller'
    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.SELLER)
    def is_superadmin(self): return self.role == self.Roles.SUPERADMIN or self.is_superuser
    def is_admin(self): return self.role == self.Roles.ADMIN or self.is_staff
    def is_seller(self): return self.role == self.Roles.SELLER
