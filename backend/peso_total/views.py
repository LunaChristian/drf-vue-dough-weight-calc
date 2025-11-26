from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response

from .serializers import PesoTotalMasaSerializer
# Create your views here.

class CalculoPesoTotalMasa(APIView):
    """
    Calcula el peso total de la masa en base al peso de cada pizza.
    """
    
    def post(self, request):
        serializer = PesoTotalMasaSerializer(data=request.data)
        
        if serializer.is_valid():
            cantidad_pizzas = serializer.validated_data['cantidad_pizzas']
            peso_por_pizza = serializer.validated_data['peso_por_pizza']
            
            peso_total_masa = (cantidad_pizzas * peso_por_pizza) / 1000
            
            return Response(
                {
                    "peso_total_masa": peso_total_masa,
                    "detalle": {
                        "cantidad_pizzas": cantidad_pizzas,
                        "peso_por_pizza": peso_por_pizza,
                    }
                },
                status=status.HTTP_200_OK
            )
        else: 
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            