from django import forms
from .models import Item

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ["name", "description", "price"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Item name"}),
            "description": forms.Textarea(attrs={"rows": 3, "placeholder": "Optional description"}),
            "price": forms.NumberInput(attrs={"step": "0.01"}),
        }
