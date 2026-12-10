from django.db import models

class CategoryManager(models.Manager):
    def expensive_items(self):
        return self.filter(price__gt=100)

    def cheap_items(self):
        return self.filter(price__lt=10)

class Item(models.Model):
    title = models.CharField()
    price = models.IntegerField()
    category = models.CharField()
    objects = CategoryManager()

    def __str__(self):
        return self.title