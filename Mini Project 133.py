#Vehicle Rental System

from datetime import datetime, timedelta


class Vehicle:
    def __init__(self, vehicle_id, brand, base_rate):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.base_rate = base_rate
        self.is_available = True

    def calculate_rent(self, days):
        """Polymorphic method - overridden by subclasses"""
        return days * self.base_rate

    def __str__(self):
        return f"{self.__class__.__name__}({self.vehicle_id}, {self.brand}, Rate: {self.base_rate}, Available: {self.is_available})"



class Bike(Vehicle):
    def calculate_rent(self, days):
        
        rent = super().calculate_rent(days)
        if days > 5:
            rent *= 0.9  
        return rent



class Car(Vehicle):
    def calculate_rent(self, days):
      
        rent = super().calculate_rent(days)
        if days <= 2:
            rent += 50  
        return rent



class Customer:
    customer_count = 0  

    def __init__(self, name):
        self.name = name
        self.rented_vehicles = []
        Customer.customer_count += 1

    def rent_vehicle(self, rental):
        self.rented_vehicles.append(rental)

    def return_vehicle(self, rental):
        self.rented_vehicles.remove(rental)

    @classmethod
    def total_customers(cls):
        return cls.customer_count

    def __str__(self):
        return f"Customer({self.name}, Rented: {len(self.rented_vehicles)})"



class Rental:
    def __init__(self, customer, vehicle, days):
        if not vehicle.is_available:
            raise ValueError(f"{vehicle} is not available for rent!")

        self.customer = customer
        self.vehicle = vehicle
        self.days = days
        self.start_date = datetime.now()
        self.end_date = self.start_date + timedelta(days=days)
        self.cost = vehicle.calculate_rent(days)

     
        vehicle.is_available = False
        customer.rent_vehicle(self)

    def return_vehicle(self):
        self.vehicle.is_available = True
        self.customer.return_vehicle(self)

    @staticmethod
    def format_currency(amount):
        return f"${amount:,.2f}"

    def __str__(self):
        return (f"Rental(Customer: {self.customer.name}, Vehicle: {self.vehicle.brand}, "
                f"Days: {self.days}, Cost: {Rental.format_currency(self.cost)})")


# ---------------- Example Usage ---------------- #
if __name__ == "__main__":
  
    bike1 = Bike("B001", "Yamaha", 20)
    car1 = Car("C001", "Toyota", 50)

   
    alice = Customer("Alice")

  
    rental1 = Rental(alice, bike1, 7)  
    print(rental1)

  
    rental2 = Rental(alice, car1, 2)  
    print(rental2)

 
    rental1.return_vehicle()
    print(f"{bike1.brand} returned, Available: {bike1.is_available}")

  
    print("Total Customers:", Customer.total_customers())

