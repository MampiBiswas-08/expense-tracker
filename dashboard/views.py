import json
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from budget.models import Budget
from expense.models import Expense
from django.db.models import Sum


@login_required
def dashboard_view(request):
    total_budget  = Budget.objects.filter(user=request.user).aggregate(Sum("amount"))
    total_expense = Expense.objects.filter(user=request.user).aggregate(Sum("amount"))
    recent_expenses = Expense.objects.filter(user=request.user).order_by("-date")[:5]

    # ── Chart data: expenses grouped by budget category ──
    category_data = (
        Expense.objects
        .filter(user=request.user)
        .values("budget__category_name")
        .annotate(total=Sum("amount"))
        .order_by("-total")
    )

    category_labels = json.dumps([item["budget__category_name"] for item in category_data]) if category_data else "[]"
    category_amounts = json.dumps([float(item["total"]) for item in category_data]) if category_data else "[]"

    context = {
        "total_budget":      total_budget["amount__sum"] or 0,
        "total_expense":     total_expense["amount__sum"] or 0,
        "remaining":         (total_budget["amount__sum"] or 0) - (total_expense["amount__sum"] or 0),
        "recent_expenses":   recent_expenses,
        "category_labels":   category_labels,
        "category_amounts":  category_amounts,
    }

    return render(request, "dashboard/dashboard.html", context)