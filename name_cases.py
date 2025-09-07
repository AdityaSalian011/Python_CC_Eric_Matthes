import this

## Personal Message:
name = 'Eric'
print(f'Hello {name}, would you like to learn some Python today?')

## Name Cases
print(name.lower())
print(name.upper())
print(name.title())

## Famous Quote:
print('Albert Einstein once said, “A person who never made a mistake never tried anything new."')

## Famous Quote 2
famous_person = 'Albert Einstein'
message = 'A person who never made a mistake never tried anything new.'
print(f'{famous_person} once said, "{message}"')

## Stripping Names:
name = ' Eric '
print(name)
print(name.rstrip())
print(name.lstrip())
print(name.strip())

## File Extensions
filename = 'python_notes.txt'
print('Remove Suffix\n')
print(f'\t{filename.removesuffix('.txt')}\n')
print('Remove Prefix\n')
print(f'\t{filename.removeprefix('python_')}')

## Number Eight:
print(5+3)
print(11-3)
print(4*2)
print(16/2)

## Favorite Number
number = 1_20_20_000
print(f'{number}Rs.')