from django.contrib import admin
from .models import Product, Material, ProductMaterial, Warehouse
# Register your models here.


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display=['product_name','product_code']


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display=['material_name']


@admin.register(ProductMaterial)
class ProductMaterialAdmin(admin.ModelAdmin):
    list_display=['product_id','material_id','quantity']

@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display=['material_id','remainder','price']
