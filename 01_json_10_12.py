from pathlib import Path
import json

##  10-12. Favorite Number Remembered:

path = Path('favorite_number.json')
if path.exists():
    content = path.read_text()
    fav_number = json.loads(content)
    print(f'Your favorite number is {fav_number}.')
else:
    fav_number = int(input('Enter your favorite number: '))
    content = json.dumps(fav_number)
    path.write_text(content)