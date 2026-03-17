from rest_framework import serializers
from budget.models import Budget
from expense.models import Expense
from django.contrib.auth import get_user_model

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model  = User
        fields = ["id", "username", "email", "phone_number"]


class BudgetSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Budget
        fields = ["id", "category_name", "amount", "date", "created_at"]
        read_only_fields = ["id", "created_at"]


class ExpenseSerializer(serializers.ModelSerializer):
    budget_name = serializers.CharField(source="budget.category_name", read_only=True)

    class Meta:
        model  = Expense
        fields = ["id", "budget", "budget_name", "note", "amount", "date"]
        read_only_fields = ["id"]