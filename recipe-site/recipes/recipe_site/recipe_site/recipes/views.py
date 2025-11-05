from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
import random
from .models import Recipe, Category
from .forms import RecipeForm, UserRegisterForm

def index(request):
    all_recipes = list(Recipe.objects.all())
    if len(all_recipes) > 5:
        random_recipes = random.sample(all_recipes, 5)
    else:
        random_recipes = all_recipes
    
    categories = Category.objects.all()
    
    context = {
        'random_recipes': random_recipes,
        'categories': categories,
    }
    return render(request, 'recipes/index.html', context)

def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    context = {
        'recipe': recipe
    }
    return render(request, 'recipes/recipe_detail.html', context)

@login_required
def add_recipe(request):
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            recipe = form.save(commit=False)
            recipe.author = request.user
            recipe.save()
            messages.success(request, 'Рецепт успешно добавлен!')
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = RecipeForm()
    
    context = {
        'form': form,
        'title': 'Добавить рецепт'
    }
    return render(request, 'recipes/add_recipe.html', context)

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Аккаунт {username} создан! Теперь вы можете войти.')
            return redirect('login')
    else:
        form = UserRegisterForm()
    
    context = {
        'form': form
    }
    return render(request, 'recipes/register.html', context)