"""A module for accessing properties of a typical restaurant/ icecream selling restaurant."""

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


class Flavors:
    """A seperate flavors class that stores ice-cream flavors."""
    def __init__(self, flavors):
        self.flavors = flavors

    def display_icecream_flavors(self):
        """Displays available icecream flavors."""
        for flavor in self.flavors:
            print(f'\n\tAvailable icecream flavors are - {flavor}')


class IceCreamStand(Restaurant):
    """A special kind of restaurant inherits attributes/methods from Restaurant class."""
    def __init__(self, restaurant_name, cuisine_type):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = Flavors(['vanilla', 'chocolate', 'butter-scotch', 'strawberry'])