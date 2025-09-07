## 10-6. Addition:
prompt = "Addition of 2 Numbers.\n"
prompt += 'Press any key to continue.\n'
prompt += 'Press "q" to quit program.\n'

while True:
    to_continue = input(prompt)
    if to_continue.lower() == 'q':
        break
    num1 = input('Enter 1st Number: ')
    num2 = input('Enter 2nd Number: ')

    try:
        num1 = int(num1)
        num2 = int(num2)
    except ValueError:
        print("Can't add anything other than integer values i.e. 1,0,-1 etc.")
    else:
        answer = num1 + num2
        print(f'{num1} + {num2} = {answer}\n')

##  10-7. Addition Calculator:
### Already Done in 10-6

## 10-8. Cats and Dogs: 
from pathlib import Path

def pet_names(file_path):
    try:
        content = file_path.read_text(encoding='utf-8')
    except FileNotFoundError:
        print(f'The file {file_path}, does not exist in this directory.')
    else:
        for line in content.splitlines():
            print(line)

pet_files = ['cats.txt', 'elephant.txt', 'dogs.txt']
for pet_file in pet_files:
    path = Path(pet_file)
    pet_names(path)

##  10-9. Silent Cats and Dogs:
def modified_pet_names(file_path):
    try:
        content = file_path.read_text(encoding='utf-8')
    except FileNotFoundError:
        pass
    else:
        for line in content.splitlines():
            print(line)

pet_files = ['cats.txt', 'elephant.txt', 'dogs.txt']
for pet_file in pet_files:
    path = Path(pet_file)
    modified_pet_names(path)

##  10-10. Common Words:
path = Path('gutenberg.txt')
content = path.read_text(encoding='utf-8')

count_the = content.lower().count('the ')
print(f"Number of times the word 'the' appeared is about {count_the} times.")