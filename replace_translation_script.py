import os
import glob
import re

html_files = glob.glob('*.html') + glob.glob('insurance-plans/*.html')

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Determine script path prefix based on depth
    prefix = "../" if "insurance-plans" in filepath else ""
    
    # The new scripts
    new_scripts = f'<script src="{prefix}assets/js/translations.js"></script>\n<script src="{prefix}assets/js/language.js"></script>\n</body>'

    # Regex to remove google translate block entirely
    content = re.sub(r'<div id="google_translate_element".*?</script>\s*</body>', new_scripts, content, flags=re.DOTALL)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print(f"Updated scripts in {filepath}")

