from django.urls import path
from .views import CalculoPesoTotalMasa

urlpatterns = [
    path('peso-total/', CalculoPesoTotalMasa.as_view(), name='peso-total'),
]