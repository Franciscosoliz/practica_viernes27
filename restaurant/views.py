from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import tables, orders
from .serializers import tablesSerializer, ordersSerializer

class tablesViewSet(viewsets.ModelViewSet):
    queryset = tables.objects.all()
    serializer_class = tablesSerializer
    permission_classes = [AllowAny]

class ordersViewSet(viewsets.ModelViewSet):
    queryset = orders.objects.all()
    permission_classes = [AllowAny]
    serializer_class = ordersSerializer

    # def perform_create(self, serializer):
    #     instance = serializer.save()
        
    #     event_data = {
    #         "order_id": instance.id,
    #         "event_type": "CREATED",
    #         "source": "WEB",
    #         "note": f"Nueva Orden guardada"
    #     }
        
    #     mongo_ser = OrderEventSerializer(data=event_data)
    #     if mongo_ser.is_valid():
    #         registrar_evento_mongo(mongo_ser.validated_data)