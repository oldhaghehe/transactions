from rest_framework import serializers
from .models import Type

# Сериализатор для модели Type (Тип)
# Используется Django Rest Framework для преобразования объектов Type в JSON-формат
class TypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Type  # Указываем модель, для которой создается сериализатор
        fields = ['id', 'name']  # Поля модели, которые будут включены в сериализованный вывод
