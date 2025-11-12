

class Product:
    def __init__(self, name, price, quantity):
        
        self.__name = name
        self.__price = price
        self.__quantity = quantity

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    
    def update_quantity(self, qty):
        if qty <= self.__quantity:
            self.__quantity -= qty
            return True
        else:
            return False


class Inventory:
    def __init__(self):
        self.products = []
        self.total_earnings = 0

    def add_product(self):
        name = input("Enter product name: ")
        price = float(input("Enter price: "))
        quantity = int(input("Enter quantity: "))
        product = Product(name, price, quantity)
        self.products.append(product)
        print("✅ Product added successfully!")

    def show_products(self):
        print("\n📦 Available Products:")
        if not self.products:
            print("No products in stock.")
            return
        for p in self.products:
            print(f"Name: {p.get_name()}, Price: ₹{p.get_price()}, Quantity: {p.get_quantity()}")

    def purchase_product(self):
        name = input("Enter product name to purchase: ")
        qty = int(input("Enter quantity to buy: "))

        for p in self.products:
            if p.get_name() == name:
                if p.update_quantity(qty):  
                    cost = p.get_price() * qty
                    self.total_earnings += cost
                    print(f"✅ Purchased {qty} x {p.get_name()} for ₹{cost}")
                    return
                else:
                    print("⚠️ Not enough stock available!")
                    return
        print("❌ Product not found!")


    def show_earnings(self):
        print(f"\n💰 Total Earnings: ₹{self.total_earnings}")


inventory = Inventory()

while True:
    print("\n=== Inventory Management System ===")
    print("1. Add Product")
    print("2. Show Products")
    print("3. Purchase Product")
    print("4. Show Total Earnings")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        inventory.add_product()
    elif choice == '2':
        inventory.show_products()
    elif choice == '3':
        inventory.purchase_product()
    elif choice == '4':
        inventory.show_earnings()
    elif choice == '5':
        print("👋 Exiting... Goodbye!")
        break
    else:
        print("❌ Invalid choice! Try again.")
