from django.shortcuts import get_object_or_404, redirect, render

from foodie_app.forms import CategoryForm
from foodie_app.models import Category
from recipes.models import Recipe
from .forms import CategoryForm, RecipeForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Create your views here.
def index(request):
    categories=Category.objects.all()
    context={"categories": categories}
    return render(request, "foodie_app/index.html", context)

def recipe(request, category_id):  
    recipes = Recipe.objects.filter(category=category_id)
    favorite_ids = set()
    if request.user.is_authenticated:
        favorite_ids = set(request.user.favorite_recipes.values_list("id", flat=True))
    category=Category.objects.get(pk=category_id)
    context={"category": category, "recipes": recipes, "favorite_ids": favorite_ids}
    return render(request, "foodie_app/recipes.html", context)

@login_required
def add_category(request):
    if request.method=="POST":
          form=CategoryForm(request.POST)
          if form.is_valid():
              form.save()
              messages.add_message(request, messages.SUCCESS,"You added category successfully") 
              return redirect( "foodie_app:index")
          else:
               return render (request, "foodie_app/add_category.html", context)            
    else:
        form= CategoryForm()
        context={"form": form}
        return render (request, "foodie_app/add_category.html", context)
    
@login_required
def add_recipe(request, category_id=None):
    category = None
    initial_data={}
    if category_id:
        category = get_object_or_404(Category, id=category_id)
        initial_data={"category":category}
        

    if request.method == "POST":
        form=RecipeForm(request.POST, request.FILES, initial=initial_data)
        if form.is_valid():
            new_recipe = form.save(commit=False)  
            new_recipe.user = request.user       
            new_recipe.save()   
            messages.add_message(request, messages.SUCCESS,"You added recipe successfully")                 
            return redirect("foodie_app:recipes", category_id=new_recipe.category.id)
    else:
        form=RecipeForm(initial=initial_data)
    context = {
        "form": form,
        "category": category
    }
    return render(request, 'foodie_app/add_recipe.html', context)

