import re
from urllib.parse import urlparse
import joblib

class ScamAnalyzer:
    def __init__(self):
        try:
            self.ml_model = joblib.load('scam_model.pkl')
            self.vectorizer = joblib.load('vectorizer.pkl')
            self.ml_ready = True
        except:
            self.ml_ready = False

        self.text_rules = {
            "بيانات بنكية حساسة": {"keywords": ["cvv", "otp", "رقم البطاقة", "كلمة المرور", "بياناتك البنكية", "رقم الحساب", "pin code"], "weight": 35},
            "تهديد وإغلاق الحساب": {"keywords": ["إغلاق حسابك", "إيقاف حسابك", "سيتم تعليق", "غلق الحساب", "blocked", "suspended"], "weight": 25},
            "استعجال غير طبيعي": {"keywords": ["عاجل", "فورا", "خلال 24 ساعة", "خلال ٢٤ ساعة", "urgent", "immediately"], "weight": 15},
            "جوائز وهمية": {"keywords": ["مبروك ربحت", "كسبت جائزة", "you won", "prize", "winner"], "weight": 20},
            "طلب تحديث البيانات": {"keywords": ["تحديث بياناتك", "تأكيد بياناتك", "verify your account", "update your information"], "weight": 20},
            "لهجة مصرية - استعجال": {"keywords": ["بسرعة", "حالا", "متأخرش", "ضروري جدا", "لازم ترد", "بعتلك فلوس بالغلط", "كلمني حالا"], "weight": 15},
            "فرانكو-عربيك - بيانات بنكية": {"keywords": ["rakm el card", "otp", "bta3ak", "floos", "7awel", "account", "visa", "mastercard"], "weight": 30},
            "فرانكو-عربيك - استعجال": {"keywords": ["b2sr3a", "2fl", "5alas", "elwa2t", "urgent"], "weight": 15}
        }

    def analyze(self, text):
        score = 0
        reasons = []
        text_lower = text.lower()

        for rule_name, rule_data in self.text_rules.items():
            matched_keywords = []
            for keyword in rule_data["keywords"]:
                if keyword.lower() in text_lower:
                    matched_keywords.append(keyword)
            
            if matched_keywords:
                score += rule_data["weight"]
                reasons.append(f"مؤشر قاعدة: {rule_name} (تم رصد: {', '.join(matched_keywords)})")

        if self.ml_ready:
            text_vec = self.vectorizer.transform([text])
            prediction = self.ml_model.predict(text_vec)[0]
            if prediction == 1:
                score += 65
                reasons.append("🧠 تحليل الذكاء الاصطناعي: النص يشبه أنماط الاحتيال المكتسبة.")

        urls = re.findall(r'https?://[^\s]+|www\.[^\s]+', text)
        for url in urls:
            clean_url = url.rstrip(".,!?،")
            if clean_url.startswith("www."):
                clean_url = "http://" + clean_url
            try:
                parsed = urlparse(clean_url)
                domain = parsed.netloc.lower()
                if parsed.scheme == "http":
                    score += 15
                    reasons.append("الرابط لا يستخدم اتصال آمن (HTTP)")
                if any(char.isdigit() for char in domain):
                    score += 10
                    reasons.append("اسم النطاق (Domain) يحتوي على أرقام")
            except Exception:
                score += 10
                reasons.append("تعذر تحليل الرابط، قد يكون مشبوهاً")

        final_score = min(score, 100)

        if final_score >= 70:
            level = "🔴 مرتفعة جداً"
        elif final_score >= 40:
            level = "🟠 متوسطة"
        else:
            level = "🟢 منخفضة"

        return final_score, level, reasons

analyzer = ScamAnalyzer()