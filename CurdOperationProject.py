class ClothingItem:
    def __init__(self, name, category, size, price, stock):
        self.name = name
        self.category = category
        self.size = size
        self.price = price
        self.stock = stock

    def __str__(self):
        return (f"ID: {self.id} | Name: {self.name} | Category: {self.category} | "
                f"Size: {self.size} | Price: ₹{self.price} | Stock: {self.stock}")


class ClothingInventory:
    def __init__(self):
        self.inventory = {}
        self.next_id = 1  

   
    def add_product(self, name, category, size, price, stock):
        try:
            product = ClothingItem(name, category, size, price, stock)
            product.id = self.next_id
            self.inventory[self.next_id] = product
            self.next_id += 1
            return f" Product '{product.name}' added successfully with ID {product.id}!"
        except Exception as e:
            return f" Error adding product: {e}"

   
    def show_all_products(self):
        try:
            if not self.inventory:
                print(" No products in inventory.")
                return
            for product in self.inventory.values():
                print(product)
        except Exception as e:
            print(f" Error displaying products: {e}")

   
    def view_product_details(self, product_id):
        try:
            product = self.inventory.get(product_id)
            if product:
                print(product)
            else:
                print(f" Product with ID {product_id} not found.")
        except Exception as e:
            print(f" Error viewing product: {e}")

   
    def update_product_info(self, product_id, name=None, category=None, size=None, price=None, stock=None):
        try:
            product = self.inventory.get(product_id)
            if not product:
                print(f" Product with ID {product_id} not found.")
                return

            if name:
                product.name = name
            if category:
                product.category = category
            if size:
                product.size = size
            if price is not None:
                product.price = price
            if stock is not None:
                product.stock = stock

            print(f"Product {product_id} details updated successfully!")
        except Exception as e:
            print(f" Error updating product: {e}")

   
    def remove_product(self, product_id):
        try:
            if product_id in self.inventory:
                deleted_product = self.inventory[product_id].name
                del self.inventory[product_id]
                print(f"🗑️ Product '{deleted_product}' (ID {product_id}) removed from inventory!")
            else:
                print(f" Product with ID {product_id} not found.")
        except Exception as e:
            print(f" Error removing product: {e}")



store = ClothingInventory()

print(store.add_product("T-Shirt", "Casual", "M", 499, 20))
print(store.add_product("Jeans", "Denim", "L", 1199, 15))
print(store.add_product("Jacket", "Winter", "XL", 2499, 8))

print("\n All Products:")
store.show_all_products()

print("\n Update Product Info:")
store.update_product_info(2, stock=12, price=1099)

print("\n View Product Details (ID 2):")
store.view_product_details(2)

print("\n Remove Product (ID 1):")
store.remove_product(1)

print("\n Inventory After Deletion:")
store.show_all_products()
