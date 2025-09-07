##  9-1. Restaurant:
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f'{self.restaurant_name.title()} serves {self.cuisine_type.title()} style cuisine.')

    def open_restaurant(self):
        print(f'{self.restaurant_name.title()} Restaurant is Now Open!')
    

restaurant = Restaurant('mamledar misal', 'maharashtran')
print(restaurant.restaurant_name)
print(restaurant.cuisine_type)

restaurant.describe_restaurant()
restaurant.open_restaurant()

## 9-2. Three Restaurants:
restaurant1 = Restaurant('nihao fyn shit', 'chinese')
restaurant1.describe_restaurant()

restaurant2 = Restaurant('shangrila frontier', 'japanese')
restaurant2.describe_restaurant()

restaurant3 = Restaurant('freedom🦅', 'american')
restaurant3.describe_restaurant()

##  9-3. Users:
### Boring/ Repetitive. Not doing It!