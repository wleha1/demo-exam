import os, csv, django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop.settings')
django.setup()
from main.models import Product, User

def import_products():
    with open('Product.csv', mode='r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f, delimiter=';')
        for row in reader:
            Product.objects.create(
                sku=row['Артикул'],
                name=row['Наименование товара'],
                unit=row['Единица измерения'],
                price=row['Цена'],
                supplier=row['Поставщик'],
                manufacturer=row['Производитель'],
                category=row['Категория товара'],
                discount=row['Действующая скидка'] or 0,
                quantity=row['Кол-во на складе'] or 0,
                description=row.get('Описание товара', ''),
            )
            print(f"Продукт: {row['Артикул']}")

def import_users():
    role_map = {
        'Администратор': 'admin',
        'Менеджер': 'manager',
        'Авторизированный клиент': 'user',
    }
    with open('user_import.csv', mode='r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f, delimiter=';')
        for row in reader:
            User.objects.create_user(
                username=row['Логин'],
                password=row['Пароль'],
                full_name=row['ФИО'],
                role=role_map.get(row['Роль сотрудника'], 'user'),
            )
            print(f"Пользователь: {row['ФИО']}")

if __name__ == '__main__':
    import_products()
    import_users()
