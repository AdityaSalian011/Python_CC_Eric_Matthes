##  6-7. People:
person_0 = {
    'first_name': 'aditya',
    'last_name': 'salian',
    'age': 18,
    'city': 'thane'
}

person_1 = {
    'first_name': 'akila',
    'last_name': 'wila',
    'age': 25,
    'city': 'sydney'
}

person_2 = {
    'first_name': 'vikram',
    'last_name': 'rathore',
    'age': 32,
    'city': 'mumbai'
}

people = [person_0, person_1, person_2]
for person in people:
    print(f'\nFirst Name: {person['first_name'].title()}')
    print(f'Last Name: {person['last_name'].title()}')
    print(f'Age: {person['age']}')
    print(f'City: {person['city'].title()}')

##  6-8. Pets:
### Same as 6-7 Not doing it!

##  6-9. Favorite Places:
fav_places = {
    'aditya': ['hawaii', 'chongqing', 'ladakh'],
    'naruto': ['leaf village', 'stone village'],
    'ash ketchum': ['pewter city']
}

for name, places in fav_places.items():
    if len(places) == 1:
        print(f"{name.title()}'s favourite places to visit is {places[0].title()}")
    elif len(places) > 1:
        print(f"{name.title()}'s favourite places to visit are:")
        for place in places:
            print(f'\t{place.title()}')

##  6-10. Favorite Numbers:
### Same as 6-9 (Not Doing!)

##  6-11. Cities:
cities = {
    'chongqing': {
        'country': 'china',
        'population': 32_00_000,
        'fact': 'The metro literally runs through a residential building at Liziba Station.'
    },
    'hawaii': {
        'country': 'usa',
        'population': 3_50_000,
        'fact': "It's the most isolated big city in the world, over 3,800 km from the nearest mainland!"
    },
    'ladakh': {
        'country': 'india',
        'population': 3_00_000,
        'fact': "It's home to the world's highest motorable road at Umling La Pass (19,024 ft)."
    }
}
for city, city_info in cities.items():
    print(f'\nName of the City: {city.title()}')
    ##  6-12. Extensions:
    if city_info['country'].lower() == 'usa':
        print(f'\tCountry: {city_info['country'].upper()}')
    else:
        print(f'\tCountry: {city_info['country'].title()}')
    print(f'\tPopulation: {city_info['population']}')
    print(f'\tFact: {city_info['fact']}')