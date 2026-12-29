from django import forms
from .models import Category, Ingredient


# Форма создания категории
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name"]
        labels = {"name": "Название категории"}
        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-input", "placeholder": "Например: Супы"}
            )
        }

        error_messages = {
            "name": {
                "required": "Введите название категории",  # Обязательное
                "unique": "Категория с таким названием уже существует",  # Уникальное
                "max_length": "Название не должно превышать 40 символов",  # Максимум 40 символов
            }
        }


class IngredientForm(forms.ModelForm):
    class Meta:
        model = Ingredient
        fields = ["name", "unit"]
        labels = {"name": "Название ингредиента", "unit": "Единица измерения"}
        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-input", "placeholder": "Например: Картофель"}
            ),
            # Django возьмет единицы измерения из choices в модели
            "unit": forms.Select(attrs={"class": "form-input"}),
        }

        error_messages = {
            "name": {
                "required": "Введите название ингредиента",
                "unique": "Ингредиент с таким названием уже существует",
                "max_length": "Название не должно превышать 20 символов",
            },
            "unit": {
                "required": "Выберите единицу измерения",
                "invalid_choice": "Недопустимая единица измерения",
            },
        }
