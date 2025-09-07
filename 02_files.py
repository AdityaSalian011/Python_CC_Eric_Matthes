from pathlib import Path

## 10-4. Guest:
path = Path('guest.txt')
name = input('Enter your name: ')

content = f'Hello {name.title()}, you have been added to guest.txt file.'
path.write_text(content)

##  10-5. Guest Book:
path = Path('guest_book.txt')

prompt = "Enter your name\n"
prompt += "\tIf you wanna quit press 'q': "

content = ''
while True:
    name = input(prompt)
    if name.lower() == 'q':
        break
    content += f'{name.title()} has been added to guest_book.txt file.\n'

path.write_text(content)