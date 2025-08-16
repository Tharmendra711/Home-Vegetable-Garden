#!/usr/bin/env python
import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mygarden.settings')
django.setup()

from crop_planner.models import Crop

def populate_crops():
    crops_data = [
        {
            'name': 'Brinjal',
            'row_spacing_cm': 90,
            'in_row_spacing_cm': 60,
            'category': 'VEGETABLE',
            'planting_season': 'Year-round, best in Maha (Oct-Jan) and Yala (Mar-May)',
            'harvest_time': '60-80 days after transplanting',
            'is_vine': False,
            'is_bush': True,
        },
        {
            'name': 'Okra',
            'row_spacing_cm': 90,
            'in_row_spacing_cm': 60,
            'category': 'VEGETABLE',
            'planting_season': 'Year-round, best in Yala season (Mar-May)',
            'harvest_time': '50-60 days after sowing',
            'is_vine': False,
            'is_bush': True,
        },
        {
            'name': 'Tomato',
            'row_spacing_cm': 80,
            'in_row_spacing_cm': 50,
            'category': 'VEGETABLE',
            'planting_season': 'Year-round, best in Maha (Oct-Jan)',
            'harvest_time': '70-90 days after transplanting',
            'is_vine': False,
            'is_bush': True,
        },
        {
            'name': 'Cabbage',
            'row_spacing_cm': 40,
            'in_row_spacing_cm': 50,
            'category': 'VEGETABLE',
            'planting_season': 'Year-round, best in cool season (Dec-Mar)',
            'harvest_time': '80-100 days after transplanting',
            'is_vine': False,
            'is_bush': True,
        },
        {
            'name': 'Carrot',
            'row_spacing_cm': 25,
            'in_row_spacing_cm': 5,
            'category': 'VEGETABLE',
            'planting_season': 'Year-round, best in cool season (Dec-Mar)',
            'harvest_time': '70-90 days after sowing',
            'is_vine': False,
            'is_bush': True,
        },
        {
            'name': 'Radish',
            'row_spacing_cm': 30,
            'in_row_spacing_cm': 10,
            'category': 'VEGETABLE',
            'planting_season': 'Year-round, best in cool season (Dec-Mar)',
            'harvest_time': '30-45 days after sowing',
            'is_vine': False,
            'is_bush': True,
        },
        {
            'name': 'Common Bean (Bush)',
            'row_spacing_cm': 50,
            'in_row_spacing_cm': 15,
            'category': 'LEGUME',
            'planting_season': 'Maha (Oct-Jan) and Yala (Mar-May)',
            'harvest_time': '50-60 days after sowing',
            'is_vine': False,
            'is_bush': True,
        },
        {
            'name': 'Common Bean (Vine)',
            'row_spacing_cm': 50,
            'in_row_spacing_cm': 40,
            'category': 'LEGUME',
            'planting_season': 'Maha (Oct-Jan) and Yala (Mar-May)',
            'harvest_time': '60-70 days after sowing',
            'is_vine': True,
            'is_bush': False,
        },
        {
            'name': 'Yard-long Bean (Bush)',
            'row_spacing_cm': 60,
            'in_row_spacing_cm': 20,
            'category': 'LEGUME',
            'planting_season': 'Year-round, best in Yala (Mar-May)',
            'harvest_time': '50-60 days after sowing',
            'is_vine': False,
            'is_bush': True,
        },
        {
            'name': 'Yard-long Bean (Vine)',
            'row_spacing_cm': 90,
            'in_row_spacing_cm': 30,
            'category': 'LEGUME',
            'planting_season': 'Year-round, best in Yala (Mar-May)',
            'harvest_time': '60-70 days after sowing',
            'is_vine': True,
            'is_bush': False,
        },
        {
            'name': 'Capsicum (CA-8 / Gannoruwa Prarthana)',
            'row_spacing_cm': 40,
            'in_row_spacing_cm': 40,
            'category': 'VEGETABLE',
            'planting_season': 'Year-round, best in Maha (Oct-Jan)',
            'harvest_time': '70-90 days after transplanting',
            'is_vine': False,
            'is_bush': True,
        },
        {
            'name': 'Capsicum (HYW / LYW)',
            'row_spacing_cm': 30,
            'in_row_spacing_cm': 15,
            'category': 'VEGETABLE',
            'planting_season': 'Year-round, best in Maha (Oct-Jan)',
            'harvest_time': '70-90 days after transplanting',
            'is_vine': False,
            'is_bush': True,
        },
        {
            'name': 'Cucumber',
            'row_spacing_cm': 100,
            'in_row_spacing_cm': 100,
            'category': 'GOURD',
            'planting_season': 'Year-round, best in Yala (Mar-May)',
            'harvest_time': '50-60 days after sowing',
            'is_vine': True,
            'is_bush': False,
        },
        {
            'name': 'Bitter Gourd',
            'row_spacing_cm': 150,
            'in_row_spacing_cm': 100,
            'category': 'GOURD',
            'planting_season': 'Year-round, best in Yala (Mar-May)',
            'harvest_time': '60-70 days after sowing',
            'is_vine': True,
            'is_bush': False,
        },
        {
            'name': 'Snake Gourd',
            'row_spacing_cm': 150,
            'in_row_spacing_cm': 150,
            'category': 'GOURD',
            'planting_season': 'Year-round, best in Yala (Mar-May)',
            'harvest_time': '60-70 days after sowing',
            'is_vine': True,
            'is_bush': False,
        },
        {
            'name': 'Luffa (Ridge Gourd)',
            'row_spacing_cm': 150,
            'in_row_spacing_cm': 150,
            'category': 'GOURD',
            'planting_season': 'Year-round, best in Yala (Mar-May)',
            'harvest_time': '60-70 days after sowing',
            'is_vine': True,
            'is_bush': False,
        },
        {
            'name': 'Knol Khol',
            'row_spacing_cm': 30,
            'in_row_spacing_cm': 10,
            'category': 'VEGETABLE',
            'planting_season': 'Year-round, best in cool season (Dec-Mar)',
            'harvest_time': '60-70 days after transplanting',
            'is_vine': False,
            'is_bush': True,
        },
    ]

    created_count = 0
    updated_count = 0

    for crop_data in crops_data:
        crop, created = Crop.objects.get_or_create(
            name=crop_data['name'],
            defaults=crop_data
        )
        
        if created:
            created_count += 1
            print(f'Created crop: {crop.name}')
        else:
            # Update existing crop with new data
            for key, value in crop_data.items():
                setattr(crop, key, value)
            crop.save()
            updated_count += 1
            print(f'Updated crop: {crop.name}')

    print(f'Successfully loaded crop data. Created: {created_count}, Updated: {updated_count}')

if __name__ == '__main__':
    populate_crops()
