##  11-1. City, Country: 

def city_country(city, country, population=None):
    if population:
        formated_city_country = f'{city.title()}, {country.title()} - population {population}'
    else:
        formated_city_country = f'{city.title()}, {country.title()}'
    return formated_city_country