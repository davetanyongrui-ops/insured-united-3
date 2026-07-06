import json

new_words = {
    "Address": "地址",
    "Phone": "电话",
    "Email": "电子邮件",
    "Office Hours": "办公时间"
}

with open("assets/js/translations.js", "r", encoding="utf-8") as f:
    content = f.read()

body_start = content.find("{") + 1
body_end = content.rfind("}")
dict_str = content[body_start:body_end]

for k, v in new_words.items():
    if f'"{k}"' not in dict_str:
        dict_str += f',\n  {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}'

new_content = "window.zhDictionary = {" + dict_str + "\n};\n"
with open("assets/js/translations.js", "w", encoding="utf-8") as f:
    f.write(new_content)
