##  6-4. Glossary 2:
glossary = {
    'string': 'Characters wrapped inside quotes or ""',
    'int': 'Integer characters such as 1, -1, 0 etc.',
    'float': 'Decimal values such as 0.0, 3.147 etc.',
    'boolean': 'True or False',
    'None': 'Special characters meaning -> “no value exists."'
}

for key, value in glossary.items():
    print(f'\nKey: {key.title()}')
    print(f'Value: {value}')

##  6-5. Rivers:
rivers = {'ganga': 'india', 'nile': 'egypt', 'amazon river': 'peru'}
for river, country in rivers.items():
    print(f'The {river.title()} runs through {country.title()}')

for river in rivers.keys():
    print(f'River: {river.title()}')

for country in rivers.values():
    print(f'Country: {country.title()}')

##  6-6. Polling:

favorite_languages = { 
    'jen': 'python', 
    'sarah': 'c', 
    'edward': 'rust', 
    'phil': 'python', 
} 

students = ['akila', 'edward', 'aditya', 'jen']
for student in students:
    if student in favorite_languages.keys():
        print(f'Thank you {student.title()} for responding.')
    elif student not in favorite_languages.keys():
        print(f'{student.title()}, we are inviting you to take the poll.')