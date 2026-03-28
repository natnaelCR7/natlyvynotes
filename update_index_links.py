import json
import re

with open('extracted_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

json_str = json.dumps(data)

with open('webvisual/nativybernotes/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Using regex to replace contentData assignment safely
html = re.sub(
    r'const contentData = \[.*?\];', 
    lambda m: f'const contentData = {json_str};', 
    html, 
    flags=re.DOTALL
)

with open('webvisual/nativybernotes/index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated index.html links successfully!")
