from django.urls import path

from . import views

urlpatterns = [
    # Главная страница - список транзакций
    path("", views.TransactionListView.as_view(), name="transaction-list"),
    # Страница добавления новой транзакции
    path(
        "transaction/add/",
        views.TransactionCreateView.as_view(),
        name="transaction-add",
    ),
    # Страница редактирования транзакции по её ID
    path(
        "transaction/<int:pk>/edit/",
        views.TransactionUpdateView.as_view(),
        name="transaction-edit",
    ),
    # Страница удаления транзакции по её ID
    path(
        "transaction/<int:pk>/delete/",
        views.TransactionDeleteView.as_view(),
        name="transaction-delete",
    ),
    # AJAX-эндпоинт для загрузки категорий на основе выбранного типа
    path(
        "ajax/load-categories/", views.load_categories, name="ajax_load_categories"
    ),
    # AJAX-эндпоинт для загрузки подкатегорий на основе выбранной категории
    path(
        "ajax/load-subcategories/",
        views.load_subcategories,
        name="ajax_load_subcategories",
    ),
    # DRF API-эндпоинт для получения списка всех типов
    path("api/types/", views.TypeListAPIView.as_view(), name="type-list-api"),
]
