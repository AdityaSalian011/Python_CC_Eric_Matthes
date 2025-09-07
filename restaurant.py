"""A file that stores information about typical restaurant and an icecream restaurant."""

class Restaurant:
    """A class that stores information and functionality of a restaurant."""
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