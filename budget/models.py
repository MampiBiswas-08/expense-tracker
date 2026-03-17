from django.db import models
from django.conf import settings


class Budget(models.Model):

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    category_name = models.CharField(max_length=100)

    amount = models.DecimalField(max_digits=10, decimal_places=2)

    date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.category_name