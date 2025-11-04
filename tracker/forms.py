from django import forms

from .models import Category, Subcategory, Transaction


# Форма для создания и редактирования транзакций
class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = (
            "date",
            "status",
            "type",
            "category",
            "subcategory",
            "amount",
            "comment",
        )
        # Определение виджетов для полей формы для применения классов Bootstrap
        widgets = {
            "date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "type": forms.Select(attrs={"class": "form-select"}),
            "category": forms.Select(attrs={"class": "form-select"}),
            "subcategory": forms.Select(attrs={"class": "form-select"}),
            "amount": forms.NumberInput(attrs={"class": "form-control"}),
            "comment": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Изначально очищаем QuerySet для категорий и подкатегорий
        # Они будут заполнены динамически через JavaScript
        self.fields["category"].queryset = Category.objects.none()
        self.fields["subcategory"].queryset = Subcategory.objects.none()

        # Если в данных формы уже есть выбранный тип, фильтруем категории по нему
        if "type" in self.data:
            try:
                type_id = int(self.data.get("type"))
                self.fields["category"].queryset = Category.objects.filter(
                    type_id=type_id
                ).order_by("name")
            except (ValueError, TypeError):
                pass  # Игнорируем некорректный ввод
        # Если форма редактируется и у транзакции уже есть тип, загружаем соответствующие категории
        elif self.instance.pk and self.instance.type:
            self.fields["category"].queryset = Category.objects.filter(
                type=self.instance.type
            ).order_by("name")

        # Если в данных формы уже есть выбранная категория, фильтруем подкатегории по ней
        if "category" in self.data:
            try:
                category_id = int(self.data.get("category"))
                self.fields["subcategory"].queryset = Subcategory.objects.filter(
                    category_id=category_id
                ).order_by("name")
            except (ValueError, TypeError):
                pass  # Игнорируем некорректный ввод
        # Если форма редактируется и у транзакции уже есть категория, загружаем соответствующие подкатегории
        elif self.instance.pk and self.instance.category:
            self.fields[
                "subcategory"
            ].queryset = self.instance.category.subcategory_set.order_by("name")
