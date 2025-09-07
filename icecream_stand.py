"""A module to access/ interact properties of an icecream stand"""

from restaurant import Restaurant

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