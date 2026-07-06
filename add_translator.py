import os
import glob

html_files = glob.glob('*.html') + glob.glob('insurance-plans/*.html')

nav_insert = """          <li>
            <button class="nav-btn lang-toggle">🌐 Language</button>
            <ul class="dropdown lang-dropdown">
              <li><a href="#" onclick="doGTranslate('en|en');return false;">English</a></li>
              <li><a href="#" onclick="doGTranslate('en|zh-CN');return false;">中文 (Chinese)</a></li>
            </ul>
          </li>
        </ul>
      </nav>"""

script_insert = """<div id="google_translate_element" style="display:none;"></div>
<script type="text/javascript">
function googleTranslateElementInit() {
  new google.translate.TranslateElement({pageLanguage: 'en', includedLanguages: 'zh-CN,en', autoDisplay: false}, 'google_translate_element');
}
function doGTranslate(lang_pair) {
    if(lang_pair.value) lang_pair = lang_pair.value;
    if(lang_pair == '') return;
    var lang = lang_pair.split('|')[1];
    var teCombo = document.querySelector('.goog-te-combo');
    if (teCombo == null || document.getElementById('google_translate_element') == null || document.getElementById('google_translate_element').innerHTML.length == 0 || teCombo.length == 0 || teCombo.innerHTML.length == 0) {
        setTimeout(function() { doGTranslate(lang_pair) }, 500);
    } else {
        teCombo.value = lang;
        if (typeof(document.createEvent) == 'function') {
            var event = document.createEvent('HTMLEvents');
            event.initEvent('change', true, true);
            teCombo.dispatchEvent(event);
        } else {
            teCombo.fireEvent('onchange');
        }
    }
}
</script>
<script type="text/javascript" src="https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit"></script>
</body>"""

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if "lang-toggle" not in content:
        # Replace nav
        content = content.replace("        </ul>\n      </nav>", nav_insert)
        
        # Replace body
        content = content.replace("</body>", script_insert)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filepath}")
    else:
        print(f"Skipped {filepath}")

