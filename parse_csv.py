import os, csv, django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop.settings')
django.setup()
from main.models import Product

def import_csv():
    
    file_path = 'Product.csv'
    with open(file_path, mode='r', encoding='utf-8-sig') as f:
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
        print(f"Добавлен: {row['Артикул']}")

if __name__ == '__main__': 
    import_csv()