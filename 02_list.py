import this

##  3-8. Seeing the World:
locations = ['ching-chong', 'los-angeles', 'nyc', 'barcelona', 'jaipur']
print(locations)
print(sorted(locations))
print(locations)
print(sorted(locations, reverse=True))
print(locations)
print(locations.reverse())
print(locations.reverse())
print(locations.sort())
print(locations.sort(reverse=True))

##   3-9. Dinner Guests:
invited_guest = ['michael jackson', 'adolf hitler', 'ksi']
print(f'I would like to invite {invited_guest[0].title()} to dinner.')
print(f'No invitation to {invited_guest[1].title()}')
print(f'GET OUT! {invited_guest[2].upper()}')

## 3-5. Changing Guest List:
print(invited_guest)
cant_make_it = invited_guest[0]
print(f"{cant_make_it.title()} can't make it to dinner.")
can_make_it = 'mike tyson'
invited_guest[0] = can_make_it
print(f'I would like to invite {invited_guest[0].title()} to dinner.')
print(f'No invitation to {invited_guest[1].title()}')
print(f'GET OUT! {invited_guest[2].title()}')

##  3-6. More Guests:
print(invited_guest)
print('FOUND A BIGGER TABLE!!')
invited_guest.insert(0, 'jake paul')
invited_guest.insert(2, 'john cena')
invited_guest.append('dolly chai wala')
print('New guests added for dinner.')
print(f'I would like to invite {invited_guest[0].title()} to dinner.')
print(f'No invitation to {invited_guest[1].title()}')
print(f'GET OUT! {invited_guest[2].title()}')
print(f'I would like to invite {invited_guest[3].title()} to dinner.')
print(f'No invitation to {invited_guest[4].title()}')
print(f'GET OUT! {invited_guest[5].title()}')

print(f'No. of people invited to dinner is, {len(invited_guest)}')

##   3-11. Intentional Error:
print(invited_guest[7])

