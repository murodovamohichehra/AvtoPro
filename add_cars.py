
import os
import django
import urllib.request
from django.core.files.base import ContentFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from cars.models import Car

cars = [
    ('Chevrolet', 'Cobalt', 2023, 'Oq', 150000000, 'photo-1503376780353-7e6692767b70'),
    ('Toyota', 'Camry', 2024, 'Qora', 420000000, 'photo-1492144534655-ae79c964c9d7'),
    ('Hyundai', 'Elantra', 2023, 'Oq', 320000000, 'photo-1503736334956-4c8f8e92946d'),
    ('Kia', 'K5', 2024, 'Oq', 380000000, 'photo-1511919884226-fd3cad34687c'),
    ('BMW', '320i', 2023, 'Qora', 500000000, 'photo-1502877338535-766e1452684a'),
    ('Mercedes-Benz', 'C-Class', 2024, 'Oq', 650000000, 'photo-1552519507-da3b142c6e3d'),
    ('Lexus', 'ES', 2023, 'Ko‘k', 580000000, 'photo-1549317661-bd32c8ce0db2'),
    ('Hyundai', 'Santa Fe', 2024, 'Oq', 700000000, 'photo-1555215695-3004980ad54e'),
    ('Range Rover', 'Sport', 2023, 'Qora', 1200000000, 'photo-1541899481282-d53bffe3c35d'),
    ('Tesla', 'Model 3', 2024, 'Oq', 720000000, 'photo-1560958089-b8a1929cea89'),
]

for brand, model, year, color, price, photo_id in cars:
    car, created = Car.objects.get_or_create(
        brand=brand,
        model=model,
        defaults={
            'year': year,
            'color': color,
            'price': price,
        }
    )

    if created:
        url = f'https://images.unsplash.com/{photo_id}?auto=format&fit=crop&w=900&q=85'

        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                image_data = response.read()

            car.image.save(
                f'{brand}_{model}.jpg',
                ContentFile(image_data),
                save=True
            )
            print(f'{brand} {model} - rasm bilan qo‘shildi!')
        except Exception as error:
            print(f'{brand} {model} - rasm yuklanmadi: {error}')
    else:
        print(f'{brand} {model} avvaldan mavjud.')

print('Jarayon tugadi!')
