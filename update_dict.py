import json

new_translations = {
  "Key Benefits of Personal Accident Insurance": "个人意外保险的主要优势",
  "Protect Your Home Today": "立即保护您的家园",
  "Our Core Values": "我们的核心价值观",
  "Healthcare costs in Singapore are among the highest in the region. Through our carrier panel, we offer individual Integrated Shield Plans (IPs), SME group health insurance programmes, and comprehensive corporate medical solutions -- enabling you to secure adequate hospitalisation and surgical coverage at competitive premiums.": "新加坡的医疗费用在亚洲名列前茅。通过我们的合作保险网络，我们提供个人综合健保计划 (IPs)、中小企业团体健康保险以及全面的企业医疗解决方案——让您能以具竞争力的保费获得充足的住院和手术保障。",
  "Get a Travel Insurance Quote": "获取旅游保险报价",
  "Home Protect360": "Home Protect360 (全面保护360)",
  "Specialist Insurance Lines": "专业保险业务",
  "Promotions & Active Campaigns": "优惠活动与当前活动",
  "Contact Us": "联系我们",
  "Secure Your Health Coverage": "保障您的健康",
  "About Insured United": "关于 Insured United",
  "Speak with Our Team Today": "立即联系我们的团队",
  "Industry-Specific Packages": "行业专属配套",
  "ACRA Certified & Fully Compliant": "ACRA 认证与全面合规",
  "Plans For Everyone": "为您量身定制的计划",
  "Monday – Friday": "星期一至星期五",
  "Closed Weekends & Public Holidays": "周末与公共假期休息",
  "Ultimate Protect": "终极保障 (Ultimate Protect)",
  "/  Insurance Products  /": "/ 保险产品 /",
  "Medical & Health": "医疗及健康",
  "TourCare Plus": "TourCare Plus",
  "Quick Links": "快速链接",
  "Comprehensive Insurance": "全面保险",
  "Home Insurance -- Home Protect360 Upgrade Offer": "房屋保险 -- Home Protect360 升级优惠",
  "Mandatory Coverage Requirements (MOM)": "强制性保障要求 (MOM)",
  "Private Motor Insurance": "私人汽车保险",
  "Tailored Multi-Carrier Options": "量身定制的多机构选择",
  "Skip to main content": "跳到主要内容",
  "United": "United",
  "Promotions": "优惠活动",
  "Our Coverage Lines": "我们的保险业务",
  "Standard Plan": "标准计划",
  "We measure our success by client retention and referrals. Long-term relationships, not transactional sales, are the foundation of our practice.": "我们以客户的留存率和推荐率来衡量我们的成功。长期的客户关系，而非一次性的交易销售，才是我们业务的基石。"
}

with open("assets/js/translations.js", "r", encoding="utf-8") as f:
    content = f.read()

# Very naive extraction of the dictionary body
body_start = content.find("{") + 1
body_end = content.rfind("}")

dict_str = content[body_start:body_end]

# Append new translations
for k, v in new_translations.items():
    # Make sure we don't duplicate
    if f'"{k}"' not in dict_str:
        dict_str += f',\n  {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}'

new_content = "window.zhDictionary = {" + dict_str + "\n};\n"

with open("assets/js/translations.js", "w", encoding="utf-8") as f:
    f.write(new_content)

print("Appended new translations.")
