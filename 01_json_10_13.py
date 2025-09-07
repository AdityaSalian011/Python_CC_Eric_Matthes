from pathlib import Path
import json

## 10-13. User Dictionary:
def get_user_details(file_path):
    """Retrieves information from user and stores them in specific file path in json format."""
    f_name = input('Enter your first name: ')
    l_name = input('Enter your last name: ')
    age = int(input('Enter your age: '))

    user_info = {
        'first_name': f_name,
        'last_name': l_name,
        'age': age
    }

    content = json.dumps(user_info)
    file_path.write_text(content)

def get_existing_user(file_path):
    """Retrieves json formated user info (if available)."""
    if file_path.exists():
        content = file_path.read_text()
        user_info = json.loads(content)
        return user_info
    else:
        return None

def get_user():
    """Connects both helper functions to make code pretteir/ understandable."""
    path = Path('user_information.json')
    user_info = get_existing_user(path)
    if user_info:
        print(user_info)
    else:
        get_user_details(path)

get_user()

##  10-14. Verify User:
def get_existing_user_modified(file_path):
    """Retrieves json formated user info (if available)."""
    if file_path.exists():
        content = file_path.read_text()
        user_info = json.loads(content)

        full_name = f'{user_info['first_name'].title()} {user_info['last_name'].title()}'
        prompt = f'Are you sure that your username is {full_name}?\n'
        prompt += "type 'yes' to confirm.\n"
        prompt += "type 'no' to create a new user information.\n"
        
        is_user = input(prompt)
        if is_user.lower() == 'yes':
            return user_info
    else:
        return None

def get_user_modified():
    """Connects both helper functions to make code pretteir/ understandable."""
    path = Path('user_information.json')
    user_info = get_existing_user_modified(path)
    if user_info:
        print(user_info)
    else:
        get_user_details(path)

get_user_modified()