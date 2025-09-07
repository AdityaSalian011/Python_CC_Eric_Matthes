import this

##  4-8. Cubes:
cub_till_10 = [val**3 for val in range(1,11)]

##  4-10. Slices:
print(cub_till_10[:3])
print(cub_till_10[4:7])
print(cub_till_10[-3:])

## 4-11. My Pizzas, Your Pizzas:
pizzas = ['margereta', 'cheese-burst', 'peperoni']
friend_pizzas = pizzas[:]

pizzas.append('italian')
friend_pizzas.append('pineapple')

print(' My favorite pizzas are:')
for pizza in pizzas:
    print(pizza)

print("My friend’s favorite pizzas are:")
for pizza in friend_pizzas:
    print(pizza)

##  4-12. More Loops:
print('NO ')