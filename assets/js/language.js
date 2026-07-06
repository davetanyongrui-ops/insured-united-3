// DOM Text Replacer for Semantic Localization

let currentLang = 'en';

function setLanguage(lang) {
  if (lang === currentLang) return;
  
  const dict = lang === 'zh-CN' ? window.zhDictionary : null;
  
  // Recursively walk text nodes
  function walk(node) {
    let child, next;
    switch (node.nodeType) {
      case 1:  // Element
      case 9:  // Document
      case 11: // Document fragment
        child = node.firstChild;
        while (child) {
          next = child.nextSibling;
          walk(child);
          child = next;
        }
        break;
      case 3: // Text node
        if (node.parentElement && node.parentElement.tagName !== 'SCRIPT' && node.parentElement.tagName !== 'STYLE') {
          handleText(node, dict, lang);
        }
        break;
    }
  }

  function handleText(textNode, dict, lang) {
    if (!textNode.originalText) {
      textNode.originalText = textNode.nodeValue;
    }
    
    const originalText = textNode.originalText;
    const trimmed = originalText.trim();
    
    if (!trimmed) return;

    if (lang === 'zh-CN' && dict && dict[trimmed]) {
      textNode.nodeValue = originalText.replace(trimmed, dict[trimmed]);
    } else if (lang === 'en') {
      textNode.nodeValue = originalText;
    }
  }

  walk(document.body);
  currentLang = lang;
  
  localStorage.setItem('preferred_lang', lang);

  // Update button active state
  const btns = document.querySelectorAll('.lang-btn');
  btns.forEach(btn => {
      if (btn.getAttribute('data-lang') === lang) {
          btn.classList.add('active');
      } else {
          btn.classList.remove('active');
      }
  });
}

// Hook into existing buttons (overriding the google translate function)
window.doGTranslate = function(pair) {
    const lang = pair.split('|')[1];
    setLanguage(lang);
}

document.addEventListener('DOMContentLoaded', () => {
    const saved = localStorage.getItem('preferred_lang');
    if (saved && saved === 'zh-CN') {
        setTimeout(() => setLanguage('zh-CN'), 100);
    }
    
    // Initial button text sync
    const btns = document.querySelectorAll('.lang-btn');
    btns.forEach(btn => {
        if (btn.getAttribute('data-lang') === currentLang) {
            btn.classList.add('active');
        } else {
            btn.classList.remove('active');
        }
    });
});
