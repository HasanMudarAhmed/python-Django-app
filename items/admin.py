from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "created_at")  # الأعمدة اللي تبين بالقائمة
    search_fields = ("name", "description")         # مربع بحث بالاسم والوصف
    list_filter = ("created_at",)                   # فلترة حسب التاريخ
