import os
import glob

html_files = glob.glob("e:/AntiGravity Folders n Projects/GoNarvi/**/*.html", recursive=True)

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace email
    content = content.replace('work@gonarvi.com', 'work@gonarvi.online')
    
    # Replace Pricing nav link
    content = content.replace('<a href="/#offer">Pricing</a>', '<a href="/#contact">Contact Us</a>')

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print(f"Updated emails and nav links in {len(html_files)} files.")
