from pathlib import Path
import json

## 10-11. Favorite Number:
path = Path('favorite_number.json')
content = path.read_text()
fav_number = json.loads(content)

print(f'I know your favorite number is {fav_number}')