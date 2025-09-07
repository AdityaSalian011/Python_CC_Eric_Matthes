##  9-4. Number Served: 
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


restaurant = Restaurant('hotel malvan', 'maharashtran')
print(restaurant.num_served)

restaurant.num_served = 9
print(restaurant.num_served)

restaurant.set_number_served(13)
print(restaurant.num_served)

restaurant.increment_number_served(19)
print(restaurant.num_served)

##  9-5. Login Attempts:
### Didn't created an User class 

restaurant.reset_number_served()
print(restaurant.num_served)

restaurant.increment_number_served(4)
restaurant.increment_number_served(3)
restaurant.increment_number_served(7)
print(restaurant.num_served)

restaurant.reset_number_served()
print(restaurant.num_served)