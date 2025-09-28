from django.urls import include, path
from rest_framework.routers import DefaultRouter
from . import views

app_name = "recipes"

router = DefaultRouter()
router.register(r'recipes', views.RecipeViewSet)  # basename is optional now

urlpatterns = [
    path("", views.recipes, name="recipes"),
    path("my/", views.my_cookbook, name="my_cookbook"),
    path("<int:recipe_id>/favorite/", views.toggle_favorite, name="toggle_favorite"),
    path("<int:recipe_id>", views.recipe_detail, name="recipe_detail"),
    path("search/", views.search_results, name="search_results"),
    path("<int:recipe_id>/delete/", views.delete_recipe, name="delete_recipe"),
    path("<int:recipe_id>/edit/", views.edit_recipe, name="edit_recipe"),
    path('api/', include(router.urls)),  # includes all DRF endpoints
]
