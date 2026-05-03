from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()

manager.add_product(Product("Laptop", 1000, 5))
manager.add_product(Product("Mouse", 20, 50))
manager.add_product(Product("Keyboard", 50, 20))

print("Available products:")
manager.display_products()

print("\nTotal inventory value:", manager.total_inventory_value())
cart = Cart()

cart.add_product(manager.products[0])
cart.add_product(manager.products[1])
cart.add_product(manager.products[2])

cart.show_cart()
print("Cart total:", cart.total_price())