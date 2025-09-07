##  7-8. Deli:
sandwich_orders = ['cheese-grilled', 'potato-smash', 'beetroot-cucumber']
finished_sandwiches = []
while sandwich_orders:
    sandwich = sandwich_orders.pop()
    print(f'Prepraring your {sandwich} sandwich.')
    finished_sandwiches.append(sandwich)

for sandwich in finished_sandwiches:
    print(f'Done making {sandwich} Sandwich.')

##  7-9. No Pastrami:
sandwich_orders = ['cheese-grilled', 'pastrami','potato-smash', 'beetroot-cucumber', 'pastrami', 'pastrami']
print(sandwich_orders)
print('Deli has ran out of Pastrami.')
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')

finished_sandwiches = []

while sandwich_orders:
    sandwich = sandwich_orders.pop()
    print(f'Prepraring your {sandwich} sandwich.')
    finished_sandwiches.append(sandwich)

for sandwich in finished_sandwiches:
    print(f'Done making {sandwich} Sandwich.')

##  7-10. Dream Vacation:
vacation = {}

poll_active = True
while poll_active:
    name = input('Enter your name: ')
    place = input(' If you could visit one place in the world, where would you go?: ')

    vacation[name] = place

    decicion = input('Would you like others to make take this poll? \n\t(yes/no): ')
    if decicion.lower() == 'no':
        poll_active = False

for name, place in vacation.items():
    print(f'{name.title()} would like to visit {place.title()} for their vacation.')
