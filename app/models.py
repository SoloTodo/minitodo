from django.db import models

class Category(models.Model):
    name = models.CharField()

    def __str__(self):
        return self.name


class Brand(models.Model):
    name = models.CharField()

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField()
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    long_description = models.TextField()
    best_price = models.IntegerField()

    def __str__(self):
        return f"{self.name} ({self.category})"

