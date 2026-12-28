from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect

from .models import Recipe, Category
from .forms import CategoryForm


# Вспомогательная функция. Она будет вызываться внутри других вьюх
def is_admin(user):
    return user.is_authenticated and (user.is_staff or user.is_superuser)


# Вьюха для авторизации пользователя
def admin_login(request):
    # Если пользователь уже авторизован, то мы переносим его на страничку с рецептами
    if is_admin(request.user):
        return redirect("admin_panel:recipes")

    error = ""
    errors = {}
    email = ""

    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")

        # Если поле пустое — кладём ошибку в словарь errors под нужным ключом.
        if not email:
            errors["email"] = "Введите почту"
        if not password:
            errors["password"] = "Введите пароль"

        # Пустой словарь в Python считается ложным, поэтому not errors = «ошибок нет»
        if not errors:
            # Поиск юзера с помощью функции authenticate
            user = authenticate(request, username=email, password=password)

            if user is not None and (user.is_staff or user.is_superuser):
                login(request, user)
                return redirect("admin_panel:recipes")

            error = "Неправильный логин или пароль"

    return render(
        request,
        "admin/login.html",
        {"email": email, "error": error, "errors": errors},
    )


# Вьюха выхода
def admin_logout(request):
    logout(request)
    return redirect("admin_panel:login")


# Вьюха для получения списка рецептов
def recipes_list(request):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    # Recipe.objects - менеджер запросов, через него идет остальное, например all() - получить все записи таблицы
    recipes = Recipe.objects.all()
    return render(
        request, "admin/recipe_list.html", {"recipes": recipes}
    )  # Отрисовать шаблон и положить в контекст список объектов recipes


# Вьюха для получения списка категорий
def category_list(request):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    categories = Category.objects.all()
    return render(request, "admin/category_list.html", {"categories": categories})


def category_create(request):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    if request.method == "POST":
        form = CategoryForm(
            request.POST
        )  # Создаем экземпляр класса с привязанными данными

        if form.is_valid():  # is_valid() проверяет ошибки из Meta
            form.save()
            return redirect("admin_panel:category")
    else:
        form = CategoryForm()  # Создаем пустую форму

    return render(request, "admin/category_form.html", {"form": form})
