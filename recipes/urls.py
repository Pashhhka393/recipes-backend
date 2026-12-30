from django.urls import path
from . import views

app_name = "admin_panel"

urlpatterns = [
    path("", views.admin_login, name="login"),
    path("logout/", views.admin_logout, name="logout"),
    path("recipes/", views.admin_recipe_list, name="recipe_list"),
    path("recipes/add/", views.admin_recipe_create, name="recipe_create"),
   # path("recipes/<int:pk>/edit/", views.admin_recipe_edit, name="recipe_edit"),
    path("categories/", views.admin_category_list, name="category_list"),
    path("categories/add/", views.admin_category_create, name="category_create"),
    path("categories/<int:pk>/edit/", views.admin_category_edit, name="category_edit"),
    path(
        "categories/<int:pk>/delete/",
        views.admin_category_delete,
        name="category_delete",
    ),
    path("ingredients/", views.admin_ingredient_list, name="ingredient_list"),
    path("ingredients/add/", views.admin_ingredient_create, name="ingredient_create"),
    path(
        "ingredients/<int:pk>/edit/",
        views.admin_ingredient_edit,
        name="ingredient_edit",
    ),
    path(
        "ingredients/<int:pk>/delete/",
        views.admin_ingredient_delete,
        name="ingredient_delete",
    ),
    path("orders/", views.admin_order_list, name="order_list"),
    path("orders/<int:pk>/delete/", views.admin_order_delete, name="order_delete"),
]
