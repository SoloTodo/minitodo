from django.db import models

class Category(models.Model):
    name = models.CharField()

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField()
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    best_price = models.IntegerField()
    best_price_indexed = models.IntegerField(db_index=True)
    long_description = models.TextField()

    def __str__(self):  
        return self.name
