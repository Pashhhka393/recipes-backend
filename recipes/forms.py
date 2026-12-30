from django import forms
from .models import Category, Ingredient, Recipe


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


# Форма создания рецепта
class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = [
            "title",
            "description",
            "time_cooking",
            "complexity",
            "category",
            "price",
        ]
        labels = {
            "title": "Название рецепта",
            "description": "Описание рецепта",
            "time_cooking": "Время приготовления",
            "complexity": "Сложность",
            "category": "Категория",
            "price": "Цена",
        }
        widgets = {
            "title": forms.TextInput(
                attrs={"class": "form-input", "placeholder": "Например: Оливье"}
            ),
            "description": forms.Textarea(attrs={"class": "form-input", "rows": 4}),
            "time_cooking": forms.NumberInput(attrs={"class": "form-input"}),
            "complexity": forms.Select(attrs={"class": "form-input"}),
            "category": forms.Select(attrs={"class": "form-input"}),
            "price": forms.NumberInput(attrs={"class": "form-input", "step": "0.01"}),
        }

        error_messages = {
            "title": {
                "required": "Введите название рецепта",
                "max_length": "Название рецепта не должно превышать 20 символов",
            },
            "description": {
                "required": "Введите описание рецепта",
                "max_length": "Описание рецепта не должно превышать 250 символов",
            },
            "time_cooking": {
                "required": "Введите время приготовления",
                "invalid": "Время приготовления должно быть целым числом",
            },
            "complexity": {
                "required": "Выберите сложность рецепта",
                "invalid_choice": "Выберите сложность из списка",
            },
            "category": {
                "required": "Выберите категорию рецепта",
                "invalid_choice": "Выберите категорию из списка",
            },
            "price": {
                "invalid": "Введите цену числом",
            },
        }

    # Валидация полей описания и цены
    def clean_description(self):
        description = self.cleaned_data["description"]
        if len(description) < 50:
            raise forms.ValidationError("Описание должно содержать минимум 50 символов")
        return description

    def clean_price(self):
        price = self.cleaned_data.get("price")
        if price is not None and price <= 100:
            raise forms.ValidationError("Цена должна быть больше 100")

        return price
