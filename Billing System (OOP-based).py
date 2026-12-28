class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity


class Bill:

    def __init__(self):
        self.products = []
        self.tax_rate = 5

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        total = 0

        for product in self.products:
            total = total + product.total_price()

        return total

    def display_bill(self):

        print("\n--------------- FINAL BILL ---------------")

        print("Product\t\tPrice\tQuantity\t\tTotal")
        print("------------------------------------------")

        for product in self.products:
            print(product.name, "\t\t", product.price,
                  "\t", product.quantity,
                  "\t\t", product.total_price())

        subtotal = self.calculate_total()
        tax = subtotal * self.tax_rate / 100
        final_total = subtotal + tax

        print("------------------------------------------")
        print("Subtotal:", subtotal)
        print("Tax (5%):", tax)
        print("Final Amount:", final_total)

bill = Bill()
print("**** Billing System ****")
while True:

    print("\n1. Add Product")
    print("2. Display Bill")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter quantity: "))

        product = Product(name, price, quantity)

        bill.add_product(product)

        print("Product added successfully")

    elif choice == "2":

        bill.display_bill()

    elif choice == "3":

        print("Thank you!")
        break

    else:
        print("Invalid choice")
