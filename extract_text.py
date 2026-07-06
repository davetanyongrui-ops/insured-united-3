import os
import glob
from bs4 import BeautifulSoup
import json

html_files = glob.glob('*.html') + glob.glob('insurance-plans/*.html')
texts = set()

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
        
    # Extract text from tags that usually contain direct text
    for tag in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'a', 'button', 'span', 'li', 'td', 'th']):
        # If the tag has child tags (like <a> inside <p>), we might want to be careful.
        # But for exact matching, we can just take strings that are direct children
        for child in tag.children:
            if child.name is None: # It's a text node
                text = child.strip()
                if text and len(text) > 1 and not text.isnumeric():
                    # Check if it's not just a bunch of spaces or symbols
                    if any(c.isalpha() for c in text):
                        texts.add(text)
        
        # Also grab innerHTML if it contains spans or breaks, though it's harder to translate
        # Let's stick to text nodes for simplicity and just ensure we catch everything
        
with open('extracted_text.json', 'w', encoding='utf-8') as f:
    json.dump(list(texts), f, ensure_ascii=False, indent=2)

print(f"Extracted {len(texts)} unique text strings.")
