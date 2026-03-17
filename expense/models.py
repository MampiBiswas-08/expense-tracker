from django.db import models
from django.conf import settings
from budget.models import Budget


class Expense(models.Model):

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    budget = models.ForeignKey(Budget, on_delete=models.CASCADE)

    note = models.CharField(max_length=255)

    amount = models.DecimalField(max_digits=10, decimal_places=2)

    date = models.DateField()

    def __str__(self):
        return self.note