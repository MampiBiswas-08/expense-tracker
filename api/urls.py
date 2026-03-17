from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    RegisterAPIView, LoginAPIView,
    BudgetListCreateAPIView, BudgetDetailAPIView,
    ExpenseListCreateAPIView, ExpenseDetailAPIView,
)

app_name = "api"

urlpatterns = [
    # Auth
    path("auth/register/",     RegisterAPIView.as_view(),    name="api-register"),
    path("auth/login/",        LoginAPIView.as_view(),       name="api-login"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),

    # Budget
    path("budgets/",           BudgetListCreateAPIView.as_view(), name="budget-list"),
    path("budgets/<int:pk>/",  BudgetDetailAPIView.as_view(),     name="budget-detail"),

    # Expense
    path("expenses/",          ExpenseListCreateAPIView.as_view(), name="expense-list"),
    path("expenses/<int:pk>/", ExpenseDetailAPIView.as_view(),     name="expense-detail"),
]