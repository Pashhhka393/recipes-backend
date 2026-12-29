from django.urls import path
from . import views

app_name = "admin_panel"

urlpatterns = [
    path("", views.admin_login, name="login"),
    path("logout/", views.admin_logout, name="logout"),
    path("recipes/", views.admin_recipe_list, name="recipe_list"),
    path("categories/", views.admin_category_list, name="category_list"),
    path("categories/add/", views.admin_category_create, name="category_create"),
    path("categories/<int:pk>/edit/", views.admin_category_edit, name="category_edit"),
    path(
        "categories/<int:pk>/delete/",
        views.admin_category_delete,
        name="category_delete",
    ),
]
