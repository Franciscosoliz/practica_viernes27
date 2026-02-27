from rest_framework import serializers
from .models import tables, orders

class tablesSerializer(serializers.ModelSerializer):
    class Meta:
        model = tables
        fields = '__all__'

class ordersSerializer(serializers.ModelSerializer):
    class Meta:
        model = orders
        fields = '__all__'