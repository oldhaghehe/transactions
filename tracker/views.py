from django.http import JsonResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import TransactionForm
from .models import Category, Status, Subcategory, Transaction, Type

from rest_framework import generics
from .serializers import TypeSerializer


# Представление для отображения списка транзакций с возможностью фильтрации
class TransactionListView(ListView):
    model = Transaction
    template_name = "tracker/transaction_list.html"
    context_object_name = "transactions"

    # Переопределение метода для получения QuerySet с учетом фильтров
    def get_queryset(self):
        queryset = super().get_queryset()

        # Получение параметров фильтрации из GET-запроса
        date_from = self.request.GET.get("date_from")
        date_to = self.request.GET.get("date_to")
        status = self.request.GET.get("status")
        type = self.request.GET.get("type")
        category = self.request.GET.get("category")
        subcategory = self.request.GET.get("subcategory")

        # Применение фильтров к QuerySet
        if date_from:
            queryset = queryset.filter(date__gte=date_from)
        if date_to:
            queryset = queryset.filter(date__lte=date_to)
        if status:
            queryset = queryset.filter(status__id=status)
        if type:
            queryset = queryset.filter(type__id=type)
        if category:
            queryset = queryset.filter(category__id=category)
        if subcategory:
            queryset = queryset.filter(subcategory__id=subcategory)

        return queryset

    # Переопределение метода для добавления дополнительных данных в контекст шаблона (для фильтров)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["statuses"] = Status.objects.all()
        context["types"] = Type.objects.all()
        context["categories"] = Category.objects.all()
        context["subcategories"] = Subcategory.objects.all()
        return context


# Представление для создания новой транзакции
class TransactionCreateView(CreateView):
    model = Transaction
    form_class = TransactionForm
    template_name = "tracker/transaction_form.html"
    success_url = reverse_lazy("transaction-list")  # URL для перенаправления после успешного создания


# Представление для редактирования существующей транзакции
class TransactionUpdateView(UpdateView):
    model = Transaction
    form_class = TransactionForm
    template_name = "tracker/transaction_form.html"
    success_url = reverse_lazy("transaction-list")  # URL для перенаправления после успешного редактирования


# Представление для удаления транзакции
class TransactionDeleteView(DeleteView):
    model = Transaction
    template_name = "tracker/transaction_confirm_delete.html"
    success_url = reverse_lazy("transaction-list")  # URL для перенаправления после успешного удаления


# AJAX-представление для динамической загрузки категорий на основе выбранного типа
def load_categories(request):
    type_id = request.GET.get("type")
    categories = Category.objects.filter(type_id=type_id).order_by("name")
    # Возвращаем JSON-ответ со списком категорий
    return JsonResponse(list(categories.values("id", "name")), safe=False)


# AJAX-представление для динамической загрузки подкатегорий на основе выбранной категории
def load_subcategories(request):
    category_id = request.GET.get("category")
    subcategories = Subcategory.objects.filter(category_id=category_id).order_by("name")
    # Возвращаем JSON-ответ со списком подкатегорий
    return JsonResponse(list(subcategories.values("id", "name")), safe=False)


# DRF API-представление для получения списка всех типов
class TypeListAPIView(generics.ListAPIView):
    queryset = Type.objects.all()  # Получаем все объекты Type
    serializer_class = TypeSerializer  # Используем TypeSerializer для сериализации данных
