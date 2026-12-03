from django.db import models


class Product(models.Model):
    product_name = models.CharField(max_length=100)
    category = models.CharField(
        max_length=100,
        choices=[
            ("Electronics", "Electronics"),
            ("Clothing", "Clothing"),
            ("Furniture", "Furniture"),
            ("Groceries", "Groceries"),
        ],
    )
    price = models.FloatField()
    quantity = models.IntegerField()

    def __str__(self):
        return self.product_name + "-" + self.category