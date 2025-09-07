## 8-3. T-Shirt:
def make_shirt(size, message):
    """Some info about t-shirt"""
    print(f'T-Shirt of {size.title()} size with the following message on in')
    print(f'\t{message}')

make_shirt('medium', 'Avengers Esemble')
make_shirt(size='small', message='Turture Dede!')

##  8-4. Large Shirts:
def make_shirt(message, size='large'):
    """Some info about t-shirt"""
    print(f'T-Shirt of {size.title()} size with the following message on in')
    print(f'\t{message}')

make_shirt('I love python')

def make_shirt(size, message='I hate C++'):
    """Some info about t-shirt"""
    print(f'T-Shirt of {size.title()} size with the following message on in')
    print(f'\t{message}')

make_shirt('medium')
make_shirt('large')

make_shirt('small', "I actually don't know much about C++")

##  8-5. Cities:
def describe_city(city, country='India'):
    print(f'{city.title()} is in {country.title()}')

describe_city('banglore')
describe_city('jaipur')
describe_city('moscow', country='russia')