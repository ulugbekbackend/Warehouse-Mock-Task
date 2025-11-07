# Warehouse Management API Mock Task (Omborxona Tizimi)

Omborxona tizimi uchun REST API. Bu API yordamida ishlab chiqariladigan mahsulotlar uchun kerakli xomashyolarni hisoblash, omborda mavjud partiyalar bo‘yicha taqsimlash va yetmayotgan xomashyolarni aniqlash mumkin.

---

🖼 Skrinshotlar

Swagger Page
![Swagger page](demo_images/Warehouse-Mock-Task-1.png)

Request
![Request](demo_images/Warehouse-Mock-Task-2.png)

Response
![Response](demo_images/Warehouse-Mock-Task-3.png)

---

## Texnologiyalar

- Python 3.10
- Django 4.1.4
- Django REST Framework (DRF)
- drf-yasg (Swagger)
- SQLite3 (ma’lumotlar bazasi)
- Postman (API test qilish)

---

## Model tuzilishi

### 1. Product
Field        | Type          | Izoh
-------------|---------------|-------------------------------
product_name | CharField     | Mahsulot nomi
product_code | IntegerField  | Mahsulot kodi (unique)

### 2. Material
Field        | Type      | Izoh
-------------|----------|----------------------------
material_name | CharField | Xomashyo nomi

### 3. ProductMaterial
Field        | Type       | Izoh
-------------|-----------|-------------------------------------------
product_id   | FK(Product)| Mahsulot ID
material_id  | FK(Material)| Xomashyo ID
quantity     | Float     | Mahsulot ishlab chiqarish uchun kerakli miqdor

### 4. Warehouse
Field       | Type       | Izoh
------------|-----------|------------------------------------------
material_id | FK(Material)| Xomashyo ID
remainder   | Float      | Partiyadagi qolgan miqdor
price       | Float      | Partiyaning narxi

---

## API Endpoints

### POST /api/

Berilgan mahsulotlar ro‘yxati uchun xomashyolarni hisoblaydi va partiyalar bo‘yicha taqsimlaydi.

Request body:
```json
[
  {"product_code": 238923, "quantity": 30},
  {"product_code": 498723, "quantity": 20}
]
```
Response body:
```json
{
  "result": [
    {
      "product_name": "Koylak",
      "product_qty": 30,
      "product_materials": [
        {
          "warehouse_id": 1,
          "material_name": "Mato",
          "qty": 12,
          "price": 1500
        },
        {
          "warehouse_id": 2,
          "material_name": "Mato",
          "qty": 12,
          "price": 1600
        },
        ......
      ]
    }
  ]
}
```
> Agar xomashyo yetmasa, warehouse_id va price null bo‘ladi.

---

## Swagger UI

Swagger interfeysida API’ni test qilishingiz mumkin:

http://127.0.0.1:8000/swagger/

- Endpointlar nomi va description ko‘rinadi
- Request example bilan ishlash mumkin
- Response structure to‘liq ko‘rsatilgan

---

## Foydalanish

1. Repository ni klon qilish:

```bash
git clone https://github.com/ulugbekbackend/Warehouse-Mock-Task.git
cd Warehouse-Mock-Task
```

2. Virtualenv yaratish va aktivlashtirish:

```bash
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\Scripts\activate     # Windows
```

3. Talablarni o‘rnatish:

```bash
pip install -r requirements.txt
```

4. Migrations yaratish va qo‘llash:

```bash
python manage.py makemigrations
python manage.py migrate
```

5. SuperUser yaratish:

```bash
python manage.py createsuperuser
```

6. Serverni ishga tushirish:

```bash
python manage.py runserver
```

7. Swagger UI: http://127.0.0.1:8000/swagger/

8. Postman orqali ham endpoint test qilishingiz mumkin. API url: http://127.0.0.1:8000/api/

---

## Loyiha maqsadi

- Mahsulotlar uchun kerakli xomashyolarni hisoblash
- Ombordagi partiyalar bo‘yicha taqsimlash
- Yetmayotgan xomashyolarni ko‘rsatish
- Professional API hujjati (Swagger) bilan ishlash

---

## Qisqa xulosa

Bu loyiha Django + DRF asosida ishlab chiqilgan va real ishlab chiqarish jarayonini simulyatsiya qilish uchun qulay. Swagger orqali request/response test qilish va API hujjatlarni yaratish mumkin.