from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Category, Ingredient, Purchase, Recipe
from .forms import CategoryForm, IngredientForm, RecipeForm


# Проверка на то, что пользователь вошел в систему и он админ
def is_admin(user):
    return user.is_authenticated and (user.is_staff or user.is_superuser)


# Авторизация
def admin_login(request):
    if is_admin(request.user):
        return redirect("admin_panel:recipe_list")

    error = ""
    errors = {}
    email = ""

    # Из request (все, что пришло от браузера) можно достать разные вещи. Здесь метод POST, установить данные
    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")

        if not email:
            errors["email"] = "Введите email"
        if not password:
            errors["password"] = "Введите пароль"

        if not errors:
            user = authenticate(
                request, username=email, password=password
            )  # проверка юзера

            if user is not None and (user.is_staff or user.is_superuser):
                login(request, user)
                return redirect("admin_panel:recipe_list")
            error = "Неправильный логин или пароль"

    # Рендер шаблона авторизации
    return render(
        request, "admin/login.html", {"email": email, "error": error, "errors": errors}
    )


# Выход
def admin_logout(request):
    logout(request)
    return redirect("admin_panel:login")


# Получение рецептов
def admin_recipe_list(request):
    if not is_admin(request.user):
        return redirect("admin_panel:login")
    # Рендер шаблона списка рецептов
    return render(request, "admin/recipe_list.html")


# Список категорий
def admin_category_list(request):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    categories = Category.objects.all()
    # Рендер шаблона списка ингредиентов
    return render(request, "admin/category_list.html", {"categories": categories})


# Создание категории
def admin_category_create(request):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    if request.method == "POST":
        form = CategoryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("admin_panel:category_list")
    else:
        form = CategoryForm()

    return render(request, "admin/category_form.html", {"form": form})


# Вьюха редактирования категории
def admin_category_edit(request, pk):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    category = get_object_or_404(
        Category, pk=pk  # pk(primary key) - это id
    )  # Функция возвращает либо 404, либо категорию

    if request.method == "POST":
        form = CategoryForm(
            request.POST, instance=category
        )  # instance важно поставить, нужно обновить форму при сохранении

        if form.is_valid():
            form.save()
            return redirect("admin_panel:category_list")
    else:
        form = CategoryForm(instance=category)  # Благодаря instance поле уже заполнено

    return render(
        request, "admin/category_form.html", {"form": form, "category": category}
    )


# Вьюха удаления категории
def admin_category_delete(request, pk):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":
        # exists() делает запрос в базу и возвращает True, если у категории есть хотя бы один рецепт
        if category.recipes.exists():
            messages.error(request, "Нельзя удалить категорию: в ней есть рецепты")
            return redirect("admin_panel:category_list")

        category.delete()
        return redirect("admin_panel:category_list")

    return redirect("admin_panel:category_list")


# Вьюха получения списка ингредиентов
def admin_ingredient_list(request):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    ingredients = Ingredient.objects.all()
    return render(request, "admin/ingredient_list.html", {"ingredients": ingredients})


# Вьюха создания ингредиента
def admin_ingredient_create(request):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    if request.method == "POST":
        form = IngredientForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("admin_panel:ingredient_list")
    else:
        form = IngredientForm()

    return render(request, "admin/ingredient_form.html", {"form": form})


# Вьюха редактирования ингредиента
def admin_ingredient_edit(request, pk):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    ingredient = get_object_or_404(Ingredient, pk=pk)

    if request.method == "POST":
        form = IngredientForm(request.POST, instance=ingredient)

        if form.is_valid():
            form.save()
            return redirect("admin_panel:ingredient_list")
    else:
        form = IngredientForm(instance=ingredient)

    return render(
        request, "admin/ingredient_form.html", {"form": form, "ingredient": ingredient}
    )


# Вьюха удаления ингредиента
def admin_ingredient_delete(request, pk):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    ingredient = get_object_or_404(Ingredient, pk=pk)

    if request.method == "POST":
        ingredient.delete()
        return redirect("admin_panel:ingredient_list")

    return redirect("admin_panel:ingredient_list")


# Вьюха списка заказов
def admin_order_list(request):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    # selected_related заранее подтягивает связанных пользователя и рецепт одним запросом
    # сортировка по дате создания, новые заказы сверху. Минус означает обратный порядок
    orders = Purchase.objects.select_related("user", "recipe").order_by("-created_at")

    paginator = Paginator(orders, 5)  # делит список на страницы по 5 заказов
    page_number = request.GET.get("page")  # берёт номер страницы из адреса
    page_obj = paginator.get_page(page_number)  # безопасно возвращает нужную страницу

    return render(request, "admin/order_list.html", {"page_obj": page_obj})


# Вьюха удаления заказа
def admin_order_delete(request, pk):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    order = get_object_or_404(Purchase, pk=pk)

    if request.method == "POST":
        if order.status not in ("error", "expired"):
            messages.error(request, "Нельзя удалить заказ с этим статусом")
            return redirect("admin_panel:order_list")

        order.delete()
        return redirect("admin_panel:order_list")

    return redirect("admin_panel:order_list")


# Вьюха создания рецепта
def admin_recipe_create(request):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    if request.method == "POST":
        form = RecipeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("admin_panel:recipe_list")
    else:
        form = RecipeForm()

    return render(request, "admin/recipe_form.html", {"form": form})


# Вьюха редактирования рецепта
def admin_recipe_edit(request, pk):
    if not is_admin(request.user):
        return redirect("admin_panel:login")

    recipe = get_object_or_404(Recipe, pk=pk)

    if request.method == "POST":
        form = RecipeForm(request.POST, instance=recipe)

        if form.is_valid():
            form.save()
            return redirect("admin_panel:recipe_list")
    else:
        form = RecipeForm(instance=recipe)

    return render(request, "admin/recipe_form.html", {"form": form, "recipe": recipe})
