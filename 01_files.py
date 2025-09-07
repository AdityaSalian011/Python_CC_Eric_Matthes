from pathlib import Path

##  10-1. Learning Python:
path = Path('learning_python.txt')
content = path.read_text()
print(content)
print()

lines = content.splitlines()
for line in lines:
    print(f'{line}\n')

##  10-2. Learning C:
modified_content = ''
for line in lines:
    modified_line = line.replace('Python', 'C')
    modified_content += f'{modified_line}\n'

print(modified_content)

##  10-3. Simpler Code
for line in content.splitlines():
    print(f'{line}\n')

modified_content = ''
for line in content.splitlines():
    modified_content += f'{line.replace('Python', 'C')}\n'

print(modified_content) 