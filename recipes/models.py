from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Recipe(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()    # texto largo
    instructions = models.TextField()   
    prep_time = models.PositiveIntegerField()     # número (minutos)
    servings = models.PositiveIntegerField()       
    cost = models.DecimalField(max_digits=5, decimal_places=2)
    pub_date = models.DateTimeField(auto_now_add=True)       # fecha automática
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    author = models.ForeignKey(User, on_delete=models.CASCADE)         # unión con User

    def __str__(self):
        return self.title


class Ingredient(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)         # unión con Recipe
    name = models.CharField(max_length=100)           # texto corto
    quantity = models.CharField(max_length=100)       # texto corto, como "200 g"

    def __str__(self):
        return self.name