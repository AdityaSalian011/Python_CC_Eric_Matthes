##  9-11. Imported Admin:

import combined_restaurant as cr

restaurant = cr.Restaurant('mamledar', 'maharashtran')
restaurant.describe_restaurant()

icecream_stand = cr.IceCreamStand('hola hola', 'kashmiri')
icecream_stand.describe_restaurant()
icecream_stand.flavors.display_icecream_flavors()

print('Updating Icecream Flavors.')
icecream_stand.flavors.flavors += ['oreo-chips']
icecream_stand.flavors.display_icecream_flavors()