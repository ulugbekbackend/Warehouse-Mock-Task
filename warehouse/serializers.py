from rest_framework import serializers

class ProductRequestSerializer(serializers.Serializer):
    product_code=serializers.IntegerField()
    quantity=serializers.IntegerField()