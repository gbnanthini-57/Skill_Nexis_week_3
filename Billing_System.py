class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total(self):
        return self.price * self.quantity


class Bill:
    def __init__(self, tax_rate=18):
        self.items = []
        self.tax_rate = tax_rate

    def add_product(self, product):
        self.items.append(product)

    def subtotal(self):
        return sum(item.total() for item in self.items)

    def tax(self):
        return self.subtotal() * self.tax_rate / 100

    def grand_total(self):
        return self.subtotal() + self.tax()

    def display(self):
        print("\n" + "-" * 45)
        print(f"{'Product':<15}{'Price':>8}{'Qty':>6}{'Total':>12}")
        print("-" * 45)
        for item in self.items:
            print(f"{item.name:<15}{item.price:>8}{item.quantity:>6}{item.total():>12}")
        print("-" * 45)
        print(f"{'Subtotal':<29}{self.subtotal():>16.2f}")
        print(f"{'Tax (' + str(self.tax_rate) + '%)':<29}{self.tax():>16.2f}")
        print(f"{'Grand Total':<29}{self.grand_total():>16.2f}")
        print("-" * 45)


# ----- Main program -----
bill = Bill()

n = int(input("How many products? "))
for i in range(n):
    name = input(f"\nProduct {i + 1} name: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
    bill.add_product(Product(name, price, quantity))

bill.display()
