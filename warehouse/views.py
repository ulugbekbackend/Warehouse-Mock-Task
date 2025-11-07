from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product, Material, ProductMaterial, Warehouse

from .serializers import ProductRequestSerializer

from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

request_example = [
    {"product_code": 238923, "quantity": 30},
    {"product_code": 498723, "quantity": 20}
]


def format_number(number):
    number=float(number)
    if number.is_integer():
        return int(number)
    return number

class WarehouseCalcAPIView(APIView):

    @swagger_auto_schema(
        operation_summary="Ombordagi xomashyo hisoblash",
        operation_description="Berilgan mahsulotlar uchun kerakli xomashyolarni hisoblaydi va partiyalar bo‘yicha taqsimlaydi.",
        request_body=openapi.Schema(
            type=openapi.TYPE_ARRAY,
            items=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "product_code": openapi.Schema(type=openapi.TYPE_INTEGER),
                    "quantity": openapi.Schema(type=openapi.TYPE_INTEGER)
                },
                required=["product_code", "quantity"]
            ),
            example=request_example
        ),
        responses={200: openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                "result": openapi.Schema(
                    type=openapi.TYPE_ARRAY,
                    items=openapi.Schema(
                        type=openapi.TYPE_OBJECT,
                        properties={
                            "product_name": openapi.Schema(type=openapi.TYPE_STRING),
                            "product_qty": openapi.Schema(type=openapi.TYPE_NUMBER),
                            "product_materials": openapi.Schema(
                                type=openapi.TYPE_ARRAY,
                                items=openapi.Schema(
                                    type=openapi.TYPE_OBJECT,
                                    properties={
                                        "warehouse_id": openapi.Schema(type=openapi.TYPE_INTEGER, nullable=True),
                                        "material_name": openapi.Schema(type=openapi.TYPE_STRING),
                                        "qty": openapi.Schema(type=openapi.TYPE_NUMBER),
                                        "price": openapi.Schema(type=openapi.TYPE_NUMBER, nullable=True)
                                    }
                                )
                            )
                        }
                    )
                )
            }
        )}
    )

    def post(self, request, *args, **kwargs):
        serializer=ProductRequestSerializer(data=request.data, many=True)
        serializer.is_valid(raise_exception=True)
        products_data=serializer.validated_data
        
        result=[]
        material_used={}

        for item in products_data:
            product_code=item['product_code']
            product_qty=item['quantity']
            product_obj=Product.objects.get(product_code=product_code)
            product_materials=ProductMaterial.objects.filter(product_id=product_obj)
            materials_list=[]
            # print(product_materials)

            for pm in product_materials:
                total_needed=pm.quantity*product_qty
                material_name=pm.material_id.material_name
                warehouses=Warehouse.objects.filter(material_id=pm.material_id).order_by('id')
                # print(warehouses)

                used=material_used.get(pm.material_id.id, {})

                for wh in warehouses:
                    wh_available= wh.remainder-used.get(wh.id, 0)
                    if wh_available <= 0:
                        continue

                    take_qty=min(total_needed, wh_available)
                    if take_qty > 0:
                        materials_list.append(
                            {
                                'warehouse_id': wh.id,
                                'material_name': material_name,
                                'qty': format_number(take_qty),
                                'price': format_number(wh.price)
                            }
                        )
                        total_needed -= take_qty
                        used[wh.id]=used.get(wh.id, 0) + take_qty
                    if total_needed <= 0:
                        break

                if total_needed > 0:
                    materials_list.append(
                        {
                            'warehouse_id': None,
                            'material_name': material_name,
                            'qty': format_number(total_needed),
                            'price': None
                        }
                    )
                
                material_used[pm.material_id.id]=used

            result.append(
                {
                    'product_name': product_obj.product_name,
                    'product_qty': format_number(product_qty),
                    'product_materials': materials_list
                }
            )



        return Response(
            {
                "result":result
            }
        )
