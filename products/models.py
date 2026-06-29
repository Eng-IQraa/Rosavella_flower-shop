from django.contrib.auth.models import User
from django.db import models


class products(models.Model):
    products_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    price = models.FloatField()
    stock = models.IntegerField()
    description = models.TextField(null=True)
    image_URL = models.JSONField(blank=True, default=list)

    def __str__(self):
        return self.name


class orders(models.Model):
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    phone_number = models.IntegerField()
    productname = models.CharField(max_length=100)

    orderdbyusers = models.ManyToManyField(
        User,
        blank=True,
        through="odersUser"
    )

    def __str__(self):
        return self.productname


class odersUser(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    order = models.ForeignKey(orders, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} - {self.order.productname}"