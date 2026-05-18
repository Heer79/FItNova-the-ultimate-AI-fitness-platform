from django.contrib import admin
from .models import Meal

@admin.register(Meal)
class MealAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'calories', 'date')
    list_filter = ('date',)
    search_fields = ('name', 'user__username')
