#Restaurant Billing System


class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} (${self.price:.2f})"



class Order:
    def __init__(self, customer):
        self.customer = customer
        self.items = []   

    def add_item(self, item, qty=1):
        self.items.append((item, qty))

    def remove_item(self, item_name):
        self.items = [(item, qty) for (item, qty) in self.items if item.name != item_name]

    def total_before_tax(self):
        return sum(item.price * qty for item, qty in self.items)

    def __str__(self):
        details = [f"{item.name} x{qty} = ${item.price * qty:.2f}" for item, qty in self.items]
        return "\n".join(details) if details else "No items in order."



class Bill:
    tax_rate = 0.10  

    def __init__(self, order):
        self.order = order
        self.subtotal = order.total_before_tax()
        self.tax = self.subtotal * Bill.tax_rate
        self.total = self.subtotal + self.tax

    @staticmethod
    def format_currency(amount):
        return f"${amount:,.2f}"

    def __str__(self):
        return (f"Subtotal: {Bill.format_currency(self.subtotal)}\n"
                f"Tax ({Bill.tax_rate*100:.0f}%): {Bill.format_currency(self.tax)}\n"
                f"Total: {Bill.format_currency(self.total)}")



class Customer:
    def __init__(self, name):
        self.name = name
        self.orders = []  

    def place_order(self):
        order = Order(self)
        self.orders.append(order)
        return order

    def __str__(self):
        return f"Customer({self.name}, Orders: {len(self.orders)})"



if __name__ == "__main__":
  
    pizza = MenuItem("Pizza", 12.50)
    burger = MenuItem("Burger", 8.00)
    cola = MenuItem("Cola", 2.50)

  
    alice = Customer("Alice")
    order1 = alice.place_order()
    order1.add_item(pizza, 2)
    order1.add_item(cola, 3)
    order1.remove_item("Burger")  
    print(f"Order for {alice.name}:")
    print(order1)

 
    bill1 = Bill(order1)
    print("\nBill Summary:")
    print(bill1)
    print(f"Thank you for dining with us, {alice.name}!")