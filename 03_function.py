##  8-6. City Names:
def city_country(city, country):
    """City-Country Pairs"""
    city_country_pair = f'{city.title()}, {country.title()}'
    return city_country_pair

city_country_pair_0 = city_country('shanghai', 'china')
city_country_pair_1 = city_country('los angeles', 'USA')
city_country_pair_2 = city_country('tokyo', 'japan')

print(city_country_pair_0)
print(city_country_pair_1)
print(city_country_pair_2)

## 8-7. Album:
def make_album(artist_name, album_name, num_songs=None):
    """Music album dictionary."""
    music_album = {'artist_name': artist_name, 'album_name': album_name}

    if num_songs:
        music_album['num_songs'] = num_songs
    return music_album

album_0 = make_album('KSI', 'AATW')
print(album_0)
album_1 = make_album('KSI', 'IDK')
print(album_1)
album_2 = make_album('KSI', 'IDK', num_songs=6)
print(album_2)

##  8-8. User Albums:
while True:
    to_continue = input('\nIf you want to continue press any key.\nTo exit program press "q": ')
    if to_continue.lower() == 'q':
        break

    artist_name = input('\nEnter Artist Name: ')
    album_name = input('Enter Album Name: ')

    user_album = make_album(artist_name=artist_name, album_name=album_name)
    print(user_album)