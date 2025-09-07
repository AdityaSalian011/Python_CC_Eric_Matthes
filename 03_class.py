## 9-6. Ice Cream Stand:
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.num_served = 0

    def describe_restaurant(self):
        print(f'{self.restaurant_name.title()} serves {self.cuisine_type.title()} style cuisine.')

    def open_restaurant(self):
        print(f'{self.restaurant_name.title()} Restaurant is Now Open!')

    def set_number_served(self, num):
        self.num_served = num

    def increment_number_served(self, num):
        self.num_served += num
    
    def reset_number_served(self):
        self.num_served = 0


class IceCreamStand(Restaurant):
    """A special kind of restaurant inherits attributes/methods from Restaurant class."""
    def __init__(self, restaurant_name, cuisine_type):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = ['vanilla', 'chocolate', 'butter-scotch', 'strawberry']
    
    def display_icecream_flavors(self):
        """Displays available icecream flavors."""
        for flavor in self.flavors:
            print(f'\n\tAvailable icecream flavors are - {flavor}')

icecreamstand = IceCreamStand('walawala mountain', 'taiwanese')
icecreamstand.describe_restaurant()

icecreamstand.display_icecream_flavors()

##  9-7. Admin:
### Same as 9-6. BORINGGGGG!!

##  9-8. Privileges:
### Will modify my icecreamstand code
class IceCreamStand2(Restaurant):
    """A special kind of restaurant inherits attributes/methods from Restaurant class."""
    def __init__(self, restaurant_name, cuisine_type):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = Flavors(['vanilla', 'chocolate', 'butter-scotch', 'strawberry'])


class Flavors:
    """A seperate flavors class that stores ice-cream flavors."""
    def __init__(self, flavors):
        self.flavors = flavors

    def display_icecream_flavors(self):
        """Displays available icecream flavors."""
        for flavor in self.flavors:
            print(f'\n\tAvailable icecream flavors are - {flavor}')


icecreamstand2 = IceCreamStand2('hulahula water', 'kantonese')
icecreamstand2.describe_restaurant()

print(icecreamstand2.flavors.flavors)
icecreamstand2.flavors.display_icecream_flavors()

##  9-9. Battery Upgrade:

class Car: 
    """A simple attempt to represent a car.""" 
    def __init__(self, make, model, year): 
        """Initialize attributes to describe a car.""" 
        self.make = make 
        self.model = model 
        self.year = year 
        self.odometer_reading = 0

    def get_descriptive_name(self): 
        """Return a neatly formatted descriptive name.""" 
        long_name = f"{self.year} {self.make} {self.model}" 
        return long_name.title() 
    
    def read_odometer(self): 
        """Print a statement showing the car's mileage.""" 
        print(f"This car has {self.odometer_reading} miles on it.") 

    def update_odometer(self, mileage): 
        """Set the odometer reading to the given value.""" 
        if mileage >= self.odometer_reading: 
            self.odometer_reading = mileage 
        else: 
            print("You can't roll back an odometer!") 

    def increment_odometer(self, miles): 
        """Add the given amount to the odometer reading.""" 
        self.odometer_reading += miles 


class Battery: 
    """A simple attempt to model a battery for an electric car.""" 
    def __init__(self, battery_size=40): 
        """Initialize the battery's attributes.""" 
        self.battery_size = battery_size 

    def describe_battery(self): 
        """Print a statement describing the battery size.""" 
        print(f"This car has a {self.battery_size}-kWh battery.") 

    def get_range(self): 
        """Print a statement about the range this battery provides.""" 
        if self.battery_size == 40: 
            range = 150 
        elif self.battery_size == 65: 
            range = 225 
        print(f"This car can go about {range} miles on a full charge.")
    
    def upgrade_battery(self):
        if self.battery_size != 65:
            self.battery_size = 65


class ElectricCar(Car): 
    """Represent aspects of a car, specific to electric vehicles.""" 
    def __init__(self, make, model, year): 
        """Initialize attributes of the parent class.""" 
        super().__init__(make, model, year) 
        self.battery = Battery()

    
electricCar = ElectricCar('nissan', 'leaf', 2024)
print(electricCar.get_descriptive_name())

electricCar.battery.describe_battery()
electricCar.battery.get_range()

electricCar.battery.upgrade_battery()
electricCar.battery.describe_battery()
electricCar.battery.get_range()

