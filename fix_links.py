import os, glob
files = glob.glob('webvisual/nativybernotes/*.html')
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    content = content.replace('href="../iptool_tracker.html"', 'href="../../iptool_tracker.html"')
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
print(f"Fixed {len(files)} files!")
