from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect


def home(request):
    return redirect("accounts:login")

urlpatterns = [
    path("", home, name="home"), 
    path("admin/", admin.site.urls),

    path("accounts/", include("accounts.urls")),
    path("budget/", include("budget.urls")),
    path("expense/", include("expense.urls")),
    path("dashboard/", include("dashboard.urls")),

    # API v1 endpoints
    path("api/v1/", include("api.urls")),

    # Keep old api path for compatibility (optional)
    path("api/", include("api.urls")),
]
