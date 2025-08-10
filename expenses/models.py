from django.db import models


class Expenses(models.Model):
    CATEGORY_CHOICES = [
        ('food','Food'),
        ('transport','Transport'),
        ('shopping','Shopping'),
        ('other','Other')
    ]

    title = models.CharField(max_length=100)
    amount = models.FloatField()
    category = models.CharField(max_length=100,choices=CATEGORY_CHOICES)
    date = models.DateField()

    def __str__(self):
        return f"{self.title} -{self.amount}"
# Create your models here.
