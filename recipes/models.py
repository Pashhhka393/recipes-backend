from django.db import models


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
            ("meduim", "средне"),
            ("hard", "сложно"),
        ],  # Значение в базе - подпись для человека
    )
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="recipes"
    )  # ForeignKey как "ссылка"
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
