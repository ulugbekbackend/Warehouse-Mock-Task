from django.urls import path
from .views import WarehouseCalcAPIView

urlpatterns = [
    path('', WarehouseCalcAPIView.as_view()),
]
