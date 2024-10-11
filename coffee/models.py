from django.db import models

# no here we will create modeles for database

class Coffee(models.Model):
    name=models.CharField(max_length=255)
    price=models.FloatField()
    quantity=models.IntegerField()
    image=models.CharField(max_length=2083)
    