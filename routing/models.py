from django.db import models

# Create your models here.
class FuelStation(models.Model):
    opis_id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=2)
    fuel_price = models.DecimalField(max_digits=4, decimal_places=3)
    lat = models.FloatField(null=True)
    lon = models.FloatField(null=True)


    def __str__(self):
        return f"{self.name} {self.address}"