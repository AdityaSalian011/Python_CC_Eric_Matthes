## 9-10. Imported Restaurant:

from restaurant import Restaurant

restaurant = Restaurant('rogan spice', 'chinese')
restaurant.open_restaurant()
restaurant.describe_restaurant()

print(restaurant.num_served)

restaurant.set_number_served(3)
print(restaurant.num_served)

restaurant.increment_number_served(12)
print(restaurant.num_served)

restaurant.reset_number_served()
print(restaurant.num_served)