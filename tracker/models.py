from datetime import date

from django.db import models


# Модель для хранения статусов транзакций (например, Бизнес, Личное, Налог)
class Status(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название")

    class Meta:
        verbose_name = "Статус"
        verbose_name_plural = "Статусы"

    def __str__(self):
        return self.name


# Модель для хранения типов транзакций (например, Пополнение, Списание)
class Type(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название")

    class Meta:
        verbose_name = "Тип"
        verbose_name_plural = "Типы"

    def __str__(self):
        return self.name


# Модель для хранения категорий транзакций (например, Инфраструктура, Маркетинг)
# Категория привязана к определенному типу (Пополнение или Списание)
class Category(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название")
    type = models.ForeignKey(
        "Type", on_delete=models.PROTECT, verbose_name="Тип"
    )  # Защита от удаления типа, если к нему привязаны категории

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


# Модель для хранения подкатегорий транзакций (например, VPS, Proxy для Инфраструктуры)
# Подкатегория привязана к определенной категории
class Subcategory(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название")
    category = models.ForeignKey(
        "Category", on_delete=models.PROTECT, verbose_name="Категория"
    )  # Защита от удаления категории, если к ней привязаны подкатегории

    class Meta:
        verbose_name = "Подкатегория"
        verbose_name_plural = "Подкатегории"

    def __str__(self):
        return self.name


# Основная модель для хранения информации о транзакциях
class Transaction(models.Model):
    date = models.DateField(
        default=date.today, verbose_name="Дата"
    )  # Дата транзакции, по умолчанию - текущая
    status = models.ForeignKey(
        "Status", on_delete=models.PROTECT, verbose_name="Статус"
    )  # Статус транзакции
    type = models.ForeignKey(
        "Type", on_delete=models.PROTECT, verbose_name="Тип"
    )  # Тип транзакции (Пополнение/Списание)
    category = models.ForeignKey(
        "Category", on_delete=models.PROTECT, verbose_name="Категория"
    )  # Категория транзакции
    subcategory = models.ForeignKey(
        "Subcategory", on_delete=models.PROTECT, verbose_name="Подкатегория"
    )  # Подкатегория транзакции
    amount = models.DecimalField(
        max_digits=10, decimal_places=2, verbose_name="Сумма"
    )  # Сумма транзакции
    comment = models.TextField(
        blank=True, verbose_name="Комментарий"
    )  # Комментарий к транзакции (необязательный)

    class Meta:
        verbose_name = "Транзакция"
        verbose_name_plural = "Транзакции"
        ordering = ["-date"]  # Сортировка транзакций по дате в обратном порядке

    def __str__(self):
        return f"{self.date} - {self.amount}"
