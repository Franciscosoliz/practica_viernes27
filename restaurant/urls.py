from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import tablesViewSet, ordersViewSet

router = DefaultRouter()
router.register(r"tables", tablesViewSet, basename="tables")
router.register(r"orders", ordersViewSet, basename="orders")

urlpatterns = []
urlpatterns += router.urls