from django.db import models

class Category(models.Model):
    name = models.CharField()

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField()
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    long_description = models.TextField()

    def __str__(self):
        return self.name


class Publication(models.Model):
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    store_name = models.CharField()
    price = models.IntegerField()

    def __str__(self):
        return f'{self.product} - {self.store_name}'
