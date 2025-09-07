## 8-12. Sandwiches:
def order_sandwich(*items):
    """Orders sandwiches per user preferred items on it."""
    print(f'\nYour sandwich is being made with the following toppings.')
    for item in items:
        print(f'- {item}')

order_sandwich('beetroot', 'cucumber', 'tomato')
order_sandwich('butter')
order_sandwich('egg', 'chicken')

##  8-13. User Profile:
def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user.""" 
    user_info['first_name'] = first.title()
    user_info['last_name'] = last.title()
    return user_info

user_profile = build_profile('aditya', 'salian', age=18, weight_in_kg=73, mildly_autistic=True)
print(user_profile)

## 8-14. Cars:
### Same as 8-13 Not Doing It!