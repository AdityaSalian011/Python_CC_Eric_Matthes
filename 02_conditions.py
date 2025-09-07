##  5-8. Hello Admin:
usernames = ['admin', 'aditya', 'akila', 'guts', 'grifitth']
for username in usernames:
    if username.lower() == 'admin':
        print(f'Hello {username.title()}, would you like to see a status report?')
    else:
        print(f'Hello {username.title()}, thank you for logging in again.')

##  5-9. No Users:
users = []
if users:
    print('We have some users.')
else:
    print('We need to find some users!')

## 5-10. Checking Usernames:
current_users = ['Admin', 'AKIla', 'Aditya', 'Guts', 'Griffith']
new_users = ['Bjorn', 'Thorus', 'Akila', 'Guts', 'Prometheus']

copy_current_users = [user.lower() for user in current_users]

for username in new_users:
    if username.lower() in copy_current_users:
        print(f'{username} username already exists. Enter a different username.')
    else:
        print(f'{username} username is available.')

##  5-11. Ordinal Numbers:
nums = list(range(1,10))
for num in nums:
    if num == 1:
        print(f'{num}st ', end='')
    elif num == 2:
        print(f'{num}nd ', end='')
    elif num == 3:
        print(f'{num}rd ', end='')
    else:
        print(f'{num}th ', end='')