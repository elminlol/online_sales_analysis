from product import Product
from product_manager import ProductManager

manager = ProductManager()

p1 = Product("laptop", 1200, 5)
p2 = Product("mis", 30, 10)
p3 = Product("tastatura", 80, 7)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

print("trenutni inventar u prodavnici:")
manager.display_all_products()
print(f"ukupna vrijednost inventara: {manager.total_inventory_value()} km")