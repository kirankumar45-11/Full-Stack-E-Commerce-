import os
import shutil
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shopverse.settings')
django.setup()

from products.models import Product, ProductImage, Category

# Source directory where images are currently located
source_dir = r'C:\Users\ASUS\.gemini\antigravity\brain\2dffb8b1-45e4-4470-ae7f-317378820dcb'

# Destination directories
media_root = os.path.join(os.getcwd(), 'media')
product_img_dir = os.path.join(media_root, 'products')
category_img_dir = os.path.join(media_root, 'categories')

os.makedirs(product_img_dir, exist_ok=True)
os.makedirs(category_img_dir, exist_ok=True)

# Mappings: (Model Name, Source Pattern, Dest Name, Model Type)
mappings = [
    ('iPhone 15 Pro Max', 'iphone_15_pro_max', 'iphone_15_pro_max.png', 'product'),
    ('Samsung Galaxy S24 Ultra', 'samsung_s24_ultra', 'samsung_s24_ultra.png', 'product'),
    ('MacBook Pro M3', 'macbook_pro_m3', 'macbook_pro_m3.png', 'product'),
    ('Sony WH-1000XM5', 'sony_wh1000xm5', 'sony_wh1000xm5.png', 'product'),
    ('Premium Linen Shirt', 'linen_shirt', 'linen_shirt.png', 'product'),
    ('Slim Fit Chinos', 'chinos', 'chinos.png', 'product'),
    ('Silk Evening Dress', 'evening_dress', 'evening_dress.png', 'product'),
    ('Luxury Matte Lipstick', 'lipstick', 'lipstick.png', 'product'),
    ('Velvet Accent Chair', 'velvet_chair', 'velvet_chair.png', 'product'),
    ('Beauty', 'beauty_cat', 'beauty_cat.png', 'category'),
    ('Mobiles', 'mobiles_cat', 'mobiles_cat.png', 'mobiles_cat.png', 'category'), # Fixed below
]

# Correcting category mapping list
category_mappings = [
    ('Beauty', 'beauty_cat', 'beauty_cat.png'),
    ('Mobiles', 'mobiles_cat', 'mobiles_cat.png'),
    ('Furniture', 'furniture_cat', 'furniture_cat.png'),
]

product_mappings = [
    ('iPhone 15 Pro Max', 'iphone_15_pro_max', 'iphone_15_pro_max.png'),
    ('Samsung Galaxy S24 Ultra', 'samsung_s24_ultra', 'samsung_s24_ultra.png'),
    ('MacBook Pro M3', 'macbook_pro_m3', 'macbook_pro_m3.png'),
    ('Sony WH-1000XM5', 'sony_wh1000xm5', 'sony_wh1000xm5.png'),
    ('Premium Linen Shirt', 'linen_shirt', 'linen_shirt.png'),
    ('Slim Fit Chinos', 'chinos', 'chinos.png'),
    ('Silk Evening Dress', 'evening_dress', 'evening_dress.png'),
    ('Luxury Matte Lipstick', 'lipstick', 'lipstick.png'),
    ('Velvet Accent Chair', 'velvet_chair', 'velvet_chair.png'),
]

def find_source_file(pattern):
    for f in os.listdir(source_dir):
        if f.startswith(pattern) and f.endswith('.png'):
            return os.path.join(source_dir, f)
    return None

# Process Products
for name, pattern, dest_name in product_mappings:
    src = find_source_file(pattern)
    if src:
        dest_path = os.path.join(product_img_dir, dest_name)
        shutil.copy2(src, dest_path)
        print(f"Copied {src} to {dest_path}")
        
        try:
            product = Product.objects.get(name=name)
            # Check if image already exists for this product
            if not ProductImage.objects.filter(product=product).exists():
                ProductImage.objects.create(
                    product=product,
                    image=f'products/{dest_name}',
                    is_feature=True
                )
                print(f"Updated database for product: {name}")
            else:
                print(f"Product {name} already has images.")
        except Product.DoesNotExist:
            print(f"Product not found: {name}")

# Process Categories
for name, pattern, dest_name in category_mappings:
    src = find_source_file(pattern)
    if src:
        dest_path = os.path.join(category_img_dir, dest_name)
        shutil.copy2(src, dest_path)
        print(f"Copied {src} to {dest_path}")
        
        try:
            category = Category.objects.get(name=name)
            category.image = f'categories/{dest_name}'
            category.save()
            print(f"Updated database for category: {name}")
        except Category.DoesNotExist:
            print(f"Category not found: {name}")

print("Done!")
