from django.contrib import admin
from .models import Category, Recipe, Ingredient

class IngredientInline(admin.TabularInline):
    model = Ingredient
    extra = 3

class RecipeAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'prep_time', 'cost']
    list_filter = ['category']
    search_fields = ['title']
    inlines = [IngredientInline]

admin.site.register(Category)
admin.site.register(Recipe, RecipeAdmin)