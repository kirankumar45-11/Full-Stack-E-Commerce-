from django.core.management.base import BaseCommand
from django.utils.text import slugify
from products.models import Category, Product, ProductImage
from django.core.files.base import ContentFile
import requests

class Command(BaseCommand):
    help = 'Seeds sample data for ShopVerse'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding rich catalog...')

        # Main Categories
        main_categories = [
            'Beauty', 'Mobiles', 'Electronics', 'Fashion', 
            'Home Items', 'Appliances', 'Sports Items', 'Furniture'
        ]
        cat_map = {}
        for name in main_categories:
            cat, _ = Category.objects.get_or_create(name=name, defaults={'description': f'Premium {name} collection.'})
            cat_map[name] = cat

        # Fashion Subcategories
        fashion_sub = ['Men', 'Women', 'Kids']
        sub_cat_map = {}
        for name in fashion_sub:
            sub, _ = Category.objects.get_or_create(
                name=name, 
                parent=cat_map['Fashion'],
                defaults={'description': f'Exclusive {name}\'s fashion items.'}
            )
            sub_cat_map[name] = sub

        # Men's subcategories
        men_items = ['Shirts', 'Pants', 'Shoes']
        for name in men_items:
            Category.objects.get_or_create(name=f"Men's {name}", parent=sub_cat_map['Men'])

        # Women's subcategories
        women_items = ['Dresses', 'Makeup', 'Bags']
        for name in women_items:
            Category.objects.get_or_create(name=f"Women's {name}", parent=sub_cat_map['Women'])

        # Create Sample Products for key categories
        products_data = [
            # Mobiles
            {'name': 'iPhone 15 Pro Max', 'cat': cat_map['Mobiles'], 'price': 1199, 'disc': 1099, 'feat': True},
            {'name': 'Samsung Galaxy S24 Ultra', 'cat': cat_map['Mobiles'], 'price': 1299, 'disc': 1199, 'feat': True},
            # Electronics
            {'name': 'MacBook Pro M3', 'cat': cat_map['Electronics'], 'price': 1999, 'disc': 1899, 'feat': True},
            {'name': 'Sony WH-1000XM5', 'cat': cat_map['Electronics'], 'price': 399, 'disc': 349, 'feat': True},
            # Fashion - Men
            {'name': 'Premium Linen Shirt', 'cat': sub_cat_map['Men'], 'price': 89, 'disc': 69, 'feat': True},
            {'name': 'Slim Fit Chinos', 'cat': sub_cat_map['Men'], 'price': 79, 'disc': None, 'feat': False},
            # Fashion - Women
            {'name': 'Silk Evening Dress', 'cat': sub_cat_map['Women'], 'price': 299, 'disc': 249, 'feat': True},
            {'name': 'Luxury Matte Lipstick', 'cat': sub_cat_map['Women'], 'price': 45, 'disc': None, 'feat': True},
            # Furniture
            {'name': 'Velvet Accent Chair', 'cat': cat_map['Furniture'], 'price': 599, 'disc': 499, 'feat': True},
        ]

        for p in products_data:
            Product.objects.get_or_create(
                name=p['name'],
                defaults={
                    'category': p['cat'],
                    'price': p['price'],
                    'discount_price': p['disc'],
                    'description': f'Premium quality {p["name"]} for your needs.',
                    'is_featured': p['feat'],
                    'stock': 100
                }
            )

        self.stdout.write(self.style.SUCCESS('Successfully seeded rich catalog.'))

