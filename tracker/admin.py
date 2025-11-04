from django.contrib import admin

from .models import Category, Status, Subcategory, Transaction, Type


# Регистрация модели Status в админ-панели
@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ("name",)  # Отображаемые поля в списке статусов


# Регистрация модели Type в админ-панели
@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
    list_display = ("name",)  # Отображаемые поля в списке типов


# Регистрация модели Category в админ-панели
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "type")  # Отображаемые поля: название категории и ее тип
    list_filter = ("type",)  # Фильтр по типу категории


# Регистрация модели Subcategory в админ-панели
@admin.register(Subcategory)
class SubcategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "category")  # Отображаемые поля: название подкатегории и ее категория
    list_filter = ("category",)  # Фильтр по категории


# Регистрация модели Transaction в админ-панели
@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = (
        "date",
        "status",
        "type",
        "category",
        "subcategory",
        "amount",
    )  # Отображаемые поля в списке транзакций
    list_filter = (
        "date",
        "status",
        "type",
        "category",
        "subcategory",
    )  # Фильтры для транзакций
    search_fields = ("comment",)  # Поле для поиска по комментарию
