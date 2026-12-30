from django.shortcuts import render
from .models import Recipe

def recipe_list(request):
    recipes = ...
    return render(request, 'recipes/recipe_list.html', {'recipes': recipes})
