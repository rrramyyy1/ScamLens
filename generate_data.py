import pandas as pd
import random

print("⏳ جاري توليد 10,000 رسالة احتيال وسلام...")

# قوائم عشان ندخل منها كلمات عشوائية
names = ["أحمد", "محمد", "محمود", "مصطفى", "سارة", "مريم", "يوسف", "كريم", "عمر", "علي"]
amounts = ["500", "1000", "5000", "10000", "50000", "100000"]
links = ["http://fake-bank.com", "https://bit.ly/scam-link", "http://update-account.net", "https://verify-now.info"]
times = ["10 صباحاً", "2 عصراً", "5 مساءً", "8 مساءً"]

# قوالب رسائل الاحتيال (Scam)
scam_templates = [
    "عاجل يا {name}! حسابك البنكي سيتم إيقافه. يرجى تحديث بياناتك الآن من هنا: {link}",
    "مبروك يا {name}، لقد ربحت جائزة قيمتها {amount} جنيه. اضغط هنا لاستلام الجائزة: {link}",
    "فاضل 24 ساعة وتفقد حسابك يا {name}، ادخل حدث معلوماتك من هنا: {link}",
    "يا {name} أنا بعتلك {amount} جنيه بالغلط على الـ account، حول المبلغ بسرعة.",
    "تم خصم {amount} جنيه من حسابك يا {name}، للاستفسار اتصل بالبنك حالا.",
    "رقم البطاقة الخاصة بك يا {name} سيتم إلغاؤه، أرسل الـ OTP حالاً.",
    "انت الفائز معانا يا {name} في سحب الكوبونات، ابعت بياناتك عشان تستلم {amount}.",
    "urgent! your bank account is suspended, click here to verify: {link}",
    "ya {name} ana ba3tlk {amount} bel 8alat 3la el account, 7awel el mablagh b2sr3a.",
    "el account bta3ak ya {name} hy2fl, 5sh 3la el link da w 7dth el data: {link}"
]

# قوالب رسائل آمنة (Safe)
safe_templates = [
    "أهلاً يا {name}، إزيك عامل إيه؟ عايز نتقابل النهاردة الساعة {time}؟",
    "الاجتماع سيكون غداً الساعة {time} في المكتب يا {name}.",
    "شكراً لتعاملك معنا يا {name}، فاتورتك الشهرية جاهزة للدفع.",
    "رسالة تذكيرية بموعد حجز الطبيب غداً الساعة {time} يا {name}.",
    "خدمة عملاء البنك: كود التحقق الخاص بك هو {amount}، لا تشاركه مع أي شخص.",
    "تم تأكيد طلبك يا {name} بنجاح وسيتم توصيل الشحنة غداً الساعة {time}.",
    "momken tb3tly el link bta3 el video da ya {name}?",
    "el meeting bta3 el sh3'l bokra el sa3a {time} ya {name}.",
    "Your Amazon package has been delivered ya {name}. Thank you.",
    "Hi {name}, are we still meeting for lunch today at {time}?"
]

data = []

# 1. توليد 5000 رسالة احتيال
for _ in range(5000):
    template = random.choice(scam_templates)
    text = template.format(
        name=random.choice(names),
        amount=random.choice(amounts),
        link=random.choice(links),
        time=random.choice(times)
    )
    data.append({"text": text, "label": 1}) # 1 تعني نصب

# 2. توليد 5000 رسالة آمنة
for _ in range(5000):
    template = random.choice(safe_templates)
    text = template.format(
        name=random.choice(names),
        amount=random.choice(amounts),
        link=random.choice(links),
        time=random.choice(times)
    )
    data.append({"text": text, "label": 0}) # 0 تعني آمن

# 3. خلط البيانات وحفظها في ملف CSV
df = pd.DataFrame(data)
df = df.sample(frac=1).reset_index(drop=True) # خلط عشوائي
df.to_csv("dataset_10k.csv", index=False)

print("✅ تم إنشاء ملف dataset_10k.csv بنجاح وبداخله 10,000 رسالة!")