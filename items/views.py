from django.shortcuts import render, redirect
from .models import Item
from .forms import ItemForm   # ✅ استيراد الفورم

def items_list(request):
    items = Item.objects.order_by("-created_at")
    return render(request, "items/items.html", {"items": items})

def add_item(request):
    if request.method == "POST":
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("items")   # يرجع لقائمة العناصر بعد الحفظ
    else:
        form = ItemForm()
    return render(request, "items/add_item.html", {"form": form})
