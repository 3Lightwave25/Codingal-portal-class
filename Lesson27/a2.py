class Vehicle:
    def __init__(self, brand, speed): 
        self.brand = brand
        self.speed = speed

    def show_details(self):
        print("Brand:", self.brand)
        print("Speed:", self.speed, "km/h")

class Car(Vehicle):
    def __init__(self, brand, speed, fuel_type):
        super().__init__(brand, speed)
        self.fuel_type = fuel_type 

    def start(self):
        print("The car is starting with a push button!")

    def show_car_details(self):
        self.show_details()
        print("Fuel Type:", self.fuel_type)

my_car = Car("Toyota", 180, "Petrol")

print("Car Details:")
my_car.show_car_details()

print("\nStarting Car:")
my_car.start()

print("\nInheritance Check:")
print("Is Car a subclass of vehicle?", issubclass(Car, Vehicle))

 