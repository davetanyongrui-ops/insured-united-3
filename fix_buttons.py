import os
import glob
import re

html_files = glob.glob('*.html') + glob.glob('insurance-plans/*.html')

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    new_btn = r'<li><button class="nav-btn lang-toggle" id="langToggleBtn" onclick="toggleLanguage()">ZH</button></li>'

    # Remove old dropdown
    old_dropdown_regex = r'<li[^>]*>\s*<button class="nav-btn lang-toggle">🌐 Language</button>.*?</ul>\s*</li>'
    content = re.sub(old_dropdown_regex, '', content, flags=re.DOTALL)
    
    old_dropdown_regex2 = r'<li>\s*<button class="nav-btn lang-toggle".*?</ul>\s*</li>'
    content = re.sub(old_dropdown_regex2, '', content, flags=re.DOTALL)
    
    # Remove old toggle
    old_toggle_regex = r'<li><button class="nav-btn lang-toggle".*?</button></li>'
    content = re.sub(old_toggle_regex, '', content, flags=re.DOTALL)
    
    # Insert new button after contact us
    contact_regex = r'(<a href="[^"]*contact-us\.html"[^>]*>Contact Us</a></li>)'
    content = re.sub(contact_regex, r'\1\n          ' + new_btn, content, flags=re.IGNORECASE)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print(f"Updated {filepath}")
