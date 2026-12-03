from django.db import migrations

PRODUCTS = [
    ("Running Shoes", "Fashion", 1499, "👟", "Lightweight shoes for daily wear and sports."),
    ("Wrist Watch", "Accessories", 1999, "⌚", "An elegant watch designed for everyday use."),
    ("Wireless Headphones", "Electronics", 999, "🎧", "Soft ear cushions and a stylish design."),
    ("Travel Backpack", "Accessories", 1299, "🎒", "Roomy bag with a padded laptop sleeve."),
    ("Sunglasses", "Fashion", 699, "🕶️", "UV-protected lenses with a light frame."),
    ("Smartphone", "Electronics", 12999, "📱", "Bright display and long battery life."),
    ("Laptop", "Electronics", 45999, "💻", "Slim laptop for study and work."),
    ("Digital Camera", "Electronics", 18999, "📷", "Capture sharp photos on every trip."),
    ("Cotton T-Shirt", "Fashion", 499, "👕", "Breathable cotton with a regular fit."),
    ("Baseball Cap", "Fashion", 299, "🧢", "Adjustable cap for sunny days."),
    ("Coffee Mug", "Home", 249, "☕", "Ceramic mug that suits tea or coffee."),
    ("Desk Lamp", "Home", 799, "💡", "Warm light for late-night study."),
    ("Notebook Set", "Study", 199, "📒", "Ruled notebooks for classes and notes."),
    ("Game Controller", "Electronics", 1799, "🎮", "Comfortable grip with responsive buttons."),
]


def add_products(apps, schema_editor):
    Product = apps.get_model("shop", "Product")
    for name, category, price, icon, description in PRODUCTS:
        Product.objects.create(name=name, category=category, price=price,
                               icon=icon, description=description)


class Migration(migrations.Migration):
    dependencies = [("shop", "0001_initial")]
    operations = [migrations.RunPython(add_products, migrations.RunPython.noop)]
