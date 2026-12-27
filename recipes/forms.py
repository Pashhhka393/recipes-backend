from django import forms
from .models import Category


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
