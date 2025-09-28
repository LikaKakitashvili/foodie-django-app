
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from comments.forms import CommentForm
from foodie_app.forms import RecipeForm
from recipes.models import Recipe
from django.db.models import Q
from rest_framework import viewsets

from recipes.serializers import RecipeSerializer
# Create your views here.

def recipes(request):
    recipes=Recipe.objects.all()
    favorite_ids = set()
    if request.user.is_authenticated:
        favorite_ids = set(request.user.favorite_recipes.values_list("id", flat=True))
    context={"recipes": recipes, "favorite_ids": favorite_ids}

    return render(request, "recipes/recipes.html", context)

def recipe_detail(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)
    comments = recipe.comments.all()
    new_comment = None
    is_favorite = False
    if request.user.is_authenticated:
        is_favorite = recipe.favorited_by.filter(id=request.user.id).exists()

    if request.method == "POST":
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.recipe = recipe
            new_comment.user = request.user
            new_comment.save()
            return redirect(recipe.get_absolute_url())
    else:
        comment_form = CommentForm()

    context = {
        "recipe": recipe,
        "comments": comments,
        "comment_form": comment_form,
        "new_comment": new_comment,
        "is_favorite": is_favorite
    }
    return render(request, "recipes/recipe.html", context)


@login_required
def my_cookbook(request):
    user=request.user
    favorites=user.favorite_recipes.all()
    context = {"recipes": favorites, "favorite_ids": set(favorites.values_list("id", flat=True))}
    return render(request, "recipes/recipes.html", context)


@login_required
def toggle_favorite(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)
    if recipe.favorited_by.filter(id=request.user.id).exists():
        recipe.favorited_by.remove(request.user)
    else:
        recipe.favorited_by.add(request.user)
    next_url = request.GET.get("next") or recipe.get_absolute_url()
    return redirect(next_url)


def search_results(request):
    query=request.GET.get('query', '')
  
    if query:
        results = Recipe.objects.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(ingredients__icontains=query) |
            Q(directions__icontains=query) |
            Q(category__name__icontains=query)
        )
        seen_ids=set()
        unique_result=[]
        for result in results:
            if result.id not in seen_ids:
                unique_result.append(result)
                seen_ids.add(result.id)
    else:
        unique_result = []

    context={
        'query' :query,
        'results':unique_result 
    }
    return render(request, 'recipes/search_results.html' ,context)

@login_required
def delete_recipe(request, recipe_id):
    recipe=get_object_or_404(Recipe, id=recipe_id)

    if not request.user==recipe.user and not request.user.is_superuser:
        return HttpResponseForbidden()
    
    if request.method =="POST":
        recipe.delete()
        return redirect('recipes:index')
    context={"recipe": recipe}
    return render(request, "recipes/recipe_confirmation_delete.html", context)

@login_required
def edit_recipe(request, recipe_id):
    recipe=get_object_or_404(Recipe, id=recipe_id)
    if not request.user==recipe.user and not request.user.is_superuser:
        return HttpResponseForbidden()
    
    if request.method == "POST":
        form=RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect('recipes:recipe_detail', recipe_id=recipe.id)
    else:
        form=RecipeForm(instance=recipe)
    
    context={"form": form, "recipe": recipe}    
    return render(request, "recipes/recipe_form.html", context)    


class RecipeViewSet(viewsets.ModelViewSet):
    queryset=Recipe.objects.all()
    serializer_class=RecipeSerializer


    def perform_create(self, serializer):
        serializer.save(user=self.request.user)