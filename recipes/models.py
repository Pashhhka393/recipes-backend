from django.db import models
from django.contrib.auth.models import User


# Модель категории
class Category(models.Model):
    name = models.CharField(max_length=40, unique=True)

    def __str__(self):
        return self.name


# Модель рецепта
class Recipe(models.Model):
    title = models.CharField(max_length=20)
    description = models.TextField(max_length=250)
    time_cooking = models.IntegerField()
    complexity = models.CharField(
        max_length=10,
        choices=[
            ("easy", "легко"),
            ("medium", "средне"),
            ("hard", "сложно"),
        ],  # Значение в базе - подпись для человека
    )
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="recipes"
    )  # ForeignKey как "ссылка"

    # Поле ингредиента(ов)
    ingredients = models.ManyToManyField(
        "Ingredient", through="RecipeIngredient", related_name="recipes"
    )

    price = models.DecimalField(
        decimal_places=2,
        max_digits=10,
        null=True,
        blank=True,
    )

    is_deleted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# Модель ингредиентов
class Ingredient(models.Model):
    name = models.CharField(max_length=20, unique=True)
    unit = models.CharField(
        max_length=10,
        choices=[
            ("count", "шт"),
            ("liter", "л"),
            ("kilogram", "кг"),
            ("milligram", "мг"),
            ("tablespoon", "ст. л."),
        ],
    )

    def __str__(self):
        return self.name


# Модель шагов выполнения рецепта
class RecipeStep(models.Model):
    name = models.CharField(max_length=40)
    description = models.TextField(max_length=255)

    # Ссылка на рецепт, к которому относится шаг
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name="steps")

    def __str__(self):
        return self.name


# Промежуточная таблица-связка "рецепт + ингредиент"
class RecipeIngredient(models.Model):
    recipe = models.ForeignKey(
        Recipe, on_delete=models.CASCADE, related_name="recipe_ingredients"
    )
    ingredient = models.ForeignKey(
        Ingredient, on_delete=models.CASCADE, related_name="ingredient_recipes"
    )

    # Количество ингредиента
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together = ("recipe", "ingredient")

    def __str__(self):
        return f"{self.recipe.title}: {self.ingredient.name}"


# Модель изображения рецепта
class RecipeImage(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name="images")

    original_image = models.ImageField(upload_to="recipes/originals/")
    image = models.ImageField(upload_to="recipes/images/")
    thumbnail = models.ImageField(
        upload_to="recipes/thumbs/",
        blank=True,
        null=True,
    )

    is_default = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.recipe.title} — фото #{self.id}"


# Модель заказа
class Purchase(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    # Стоимость
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "не оплачено"),
            ("paid", "оплачено"),
            ("error", "ошибка оплаты"),
            ("expired", "истекло время на оплату"),
        ],
    )   

    expires_at = models.DateTimeField(
        null=True, blank=True
    )  # Время, до которого надо оплатить заказ
    paid_at = models.DateTimeField(null=True, blank=True)  # Когда оплатили
    created_at = models.DateTimeField(auto_now_add=True)  # Дата создания
    payment_link = models.URLField(max_length=500, blank=True)  # Ссылка на оплату


# Модель избранного
class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    recipe = models.ForeignKey(
        Recipe, on_delete=models.CASCADE, related_name="favorites"
    )
    favorited_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "recipe")
