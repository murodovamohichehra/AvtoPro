
from django.db import models


class Car(models.Model):
    brand = models.CharField(max_length=100, verbose_name="Avtomobil rusumi")
    model = models.CharField(max_length=100, verbose_name="Avtomobil modeli")
    year = models.PositiveIntegerField(verbose_name="Ishlab chiqarilgan yili")
    color = models.CharField(max_length=50, verbose_name="Rangi")
    image = models.ImageField(upload_to='cars/', blank=True, null=True, verbose_name="Avtomobil rasmi")
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Narxi")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"

    class Meta:
        verbose_name = "Avtomobil"
        verbose_name_plural = "Avtomobillar"

