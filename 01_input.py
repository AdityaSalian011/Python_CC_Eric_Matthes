import this

##  7-1. Rental Car:
rental_car = input('\nWhat kind of rental car would you like?: ')
print(f'\nLet me see if I can find you a {rental_car.title()}.')

##  7-2. Restaurant Seating:
num_people = input('How many people are their in you dinner group?: ')
num_people = int(num_people)
if num_people > 8:
    print(f"\nFor {num_people} you'll have to wait for a table.")
else:
    print(f'\nYour table is ready.')

##  7-3. Multiples of Ten:
num = int(input('Input a Number: '))
if num % 10 == 0:
    print(f'{num} is a Multiple of 10.')
else:
    print(f'{num} is not a Multiple of 10.')