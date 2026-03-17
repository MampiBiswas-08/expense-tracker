from django.shortcuts import render, redirect, get_object_or_404
from .models import Budget
from .forms import BudgetForm
from django.contrib.auth.decorators import login_required


@login_required
def budget_list(request):

    budgets = Budget.objects.filter(user=request.user)

    return render(request, "budget/budget_list.html", {"budgets": budgets})


@login_required
def budget_create(request):

    form = BudgetForm()

    if request.method == "POST":

        form = BudgetForm(request.POST)

        if form.is_valid():

            budget = form.save(commit=False)
            budget.user = request.user
            budget.save()

            return redirect("budget:budget_list")

    return render(request, "budget/budget_create.html", {"form": form})


@login_required
def budget_update(request, pk):

    budget = get_object_or_404(Budget, pk=pk, user=request.user)

    form = BudgetForm(instance=budget)

    if request.method == "POST":

        form = BudgetForm(request.POST, instance=budget)

        if form.is_valid():
            form.save()
            return redirect("budget:budget_list")

    return render(request, "budget/budget_update.html", {"form": form})


@login_required
def budget_delete(request, pk):

    budget = get_object_or_404(Budget, pk=pk, user=request.user)

    if request.method == "POST":
        budget.delete()
        return redirect("budget:budget_list")

    return render(request, "budget/budget_delete.html", {"budget": budget})