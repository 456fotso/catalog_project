from django.db import models

from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.CharField(max_length=50) # e.g., "15,000 FRS"
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name