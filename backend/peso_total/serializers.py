from rest_framework import serializers

class PesoTotalMasaSerializer(serializers.Serializer):
    
    cantidad_pizzas = serializers.IntegerField(
        min_value=1,
        help_text="Número de pizzas a preparar"
    )
    peso_por_pizza = serializers.IntegerField(
        min_value=1,
        help_text="Peso en gramos por pizza"
    )
    
    def validate(self, data):
        """
        Validaciones personalizadas a nivel de objeto
        """
        
        peso_por_pizza = data.get('peso_por_pizza')
        
        if peso_por_pizza < 120:
            raise serializers.ValidationError("Peso muy bajo para una pizza")
        if peso_por_pizza > 350:
            raise serializers.ValidationError("Peso muy alto para una pizza individual")
        return data