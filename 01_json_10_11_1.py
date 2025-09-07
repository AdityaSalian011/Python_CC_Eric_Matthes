from pathlib import Path
import json

## 10-11. Favorite Number:
path = Path('favorite_number.json')

fav_number = int(input('Enter your favorite number: '))
content = json.dumps(fav_number)
print(content)
path.write_text(content)