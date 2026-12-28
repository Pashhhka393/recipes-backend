from django.urls import path
from . import views

app_name = "admin_panel"

urlpatterns = [
    path("", views.admin_login, name="login"),
    path(
        "logout/", views.admin_logout, name="logout"
    ),  # name - это имя маршрута, по которому можно будет обращаться вьюхе
    path("recipes/", views.recipes_list, name="recipes"),
    path("categories/", views.category_list, name="category"),
    path("categories/add/", views.category_create, name="category_create"),
]

