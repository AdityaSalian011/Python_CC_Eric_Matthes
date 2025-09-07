## 7-4. Pizza Toppings:
prompt = 'Enter your desired pizza topping'
prompt += '\nType "quit" to exit program: '

pizza_toppings = set()
toppings_done = False
while not toppings_done:
    toppings = input(prompt)

    if toppings == 'quit':
        toppings_done = True
    else:
        pizza_toppings.add(toppings)
        print(f'\tAdded {toppings.title()} to your pizza')

print('Your pizza have these toppings:')
print(f'\t{pizza_toppings}')

##  7-5. Movie Tickets:
prompt = '\nEnter your age'
prompt += '\nType "quit" to exit program: '

while True:
    age = input(prompt)
    if age == 'quit':
        break
    
    age = int(age)

    if age < 3:
        ticket_price = 0
    elif age < 12:
        ticket_price = 10
    else:
        ticket_price = 15
    
    print(f'Ticket price is {ticket_price}$')

##  7-6. Three Exits:
### Already Done!

##  7-7. Infinity:
while True:
    print('...')