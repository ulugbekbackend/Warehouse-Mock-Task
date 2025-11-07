from django.db import models


class Product(models.Model):
    product_name=models.CharField(max_length=255)
    product_code=models.IntegerField(unique=True)

    def __str__(self):
        return self.product_name
    
    class Meta:
        ordering=['id']


class Material(models.Model):
    material_name=models.CharField(max_length=255)

    def __str__(self):
        return self.material_name
    
    class Meta:
        ordering=['id']


class ProductMaterial(models.Model):
    product_id=models.ForeignKey(Product, on_delete=models.CASCADE)
    material_id=models.ForeignKey(Material, on_delete=models.CASCADE)
    quantity=models.FloatField()

    def __str__(self):
        return f"{self.product_id} - {self.material_id}"
    
    class Meta:
        ordering=['id']


class Warehouse(models.Model):
    material_id=models.ForeignKey(Material, on_delete=models.CASCADE)
    remainder=models.FloatField()
    price=models.FloatField()

    def __str__(self):
        return f"{self.material_id} - {self.remainder} - {self.price}"
    
    class Meta:
        ordering=['id']