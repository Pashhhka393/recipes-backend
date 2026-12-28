from django import forms
from .models import Category


class CategoryForm(forms.ModelForm):
    # Настройки формы, важно прописать class Meta!
    class Meta:
        model = Category
        fields = ["name"]
        labels = {"name": "Название категории"}

        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-input", "placeholder": "Введите название"}
            )
        }

        error_messages = {
            "name": {
                "required": "Введите название категории",
                "unique": "Категория с таким названием уже существует",
                "max_length": "Название не должно превышать 40 символов",
            }
        }
