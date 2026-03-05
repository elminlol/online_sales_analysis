from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()
p1 = Product("ultra gaming laptop", 2500, 1)
p2 = Product("mis", 30, 10)

manager.add_product(p1)
manager.add_product(p2)

my_cart = Cart()
my_cart.add_to_cart(p1)

print(f"ukupno za naplatu: {my_cart.calculate_total()} km")