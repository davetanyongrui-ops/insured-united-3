import os
import glob
import re

html_files = glob.glob('*.html') + glob.glob('insurance-plans/*.html')

new_html = r'''<li class="lang-switcher-wrapper">
            <button class="lang-btn active" data-lang="en" onclick="setLanguage('en')">EN</button>
            <button class="lang-btn" data-lang="zh-CN" onclick="setLanguage('zh-CN')">ZH</button>
          </li>'''

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    old_btn_regex = r'<li>\s*<button class="nav-btn lang-toggle"[^>]*>.*?</button>\s*</li>'
    
    content = re.sub(old_btn_regex, new_html, content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print(f"Updated {filepath}")
