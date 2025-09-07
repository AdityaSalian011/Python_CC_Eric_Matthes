# import this

##  5-3. Alien Colors #1:
alien_color = 'green'
if alien_color == 'green':
    print('You earned 5 points!')

alien_color = 'red'
if alien_color == 'green':
    print('You earned 5 points!')

## 5-4. Alien Colors #2:
alien_color = 'yellow'
if alien_color == 'green':
    print('You earned 5 points for shooting the alien.')
else:
    print('You just earned 10 points')

## 5-5. Alien Colors #3:
alien_color = 'yellow'
if alien_color == 'green':
    points = 5
elif alien_color == 'yellow':
    points = 10
else:
    points = 15

print(f'Player just earned {points} points.')

##  5-6. Stages of Life:
age = 44
if age < 2:
    stage = 'baby'
elif age < 4:
    stage = 'toddler'
elif age < 13:
    stage = 'kid'
elif age < 20:
    stage = 'teenager'
elif age < 65:
    stage = 'adult'
elif age>=65:
    stage = 'elder'

vowels = ['a','e','i','o','u']
if stage[0] in vowels:
    print(f'You are an {stage} mate!')
else:
    print(f'You are a {stage} mate!')

## 5-7. Favorite Fruit:
fav_fruits = ['banana', 'watermelon', 'pineapple']
if 'apple' in fav_fruits:
    print('I really love apples.')
if 'banana' in fav_fruits:
    print('I really love bananas.')
if 'muskmelon' in fav_fruits:
    print('I really love muskmelons.')
if 'jackfruit' in fav_fruits:
    print('I really love jackfruits.')
if 'watermelon' in fav_fruits:
    print('I really love watermelons.')