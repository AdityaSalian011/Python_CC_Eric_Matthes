from city_assertion import city_country

def test_city_country():
    formated_city_country = city_country('banglore', 'india')
    assert formated_city_country == 'Banglore, India'

def test_city_country_population():
    formated_city_country = city_country('banglore', 'india', population=20_00_000)
    assert formated_city_country == 'Banglore, India - population 2000000'