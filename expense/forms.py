from django import forms
from .models import Expense
from budget.models import Budget


class ExpenseForm(forms.ModelForm):

    class Meta:
        model = Expense
        fields = ["budget", "note", "amount", "date"]
        widgets = {
            "note": forms.TextInput(attrs={"placeholder": "e.g. Grocery shopping"}),
            "date": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        # Pop user from kwargs — passed from view
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

        # Only show budgets belonging to this user
        if user:
            self.fields["budget"].queryset = Budget.objects.filter(user=user)
        else:
            self.fields["budget"].queryset = Budget.objects.none()