import pandas as pd
from analyzer import analyzer
from sklearn.metrics import precision_score, recall_score, f1_score, accuracy_score

def evaluate_model():
    print("🔄 جاري تحميل البيانات واختبار المحرك...")
    
    # 1. قراءة الداتا
    try:
       df = pd.read_csv('dataset_10k.csv')
    except FileNotFoundError:
        print("❌ خطأ: ملف dataset.csv غير موجود! تأكد من إنك عملته في نفس المجلد.")
        return

    # 2. تشغيل المحرك على كل رسالة في الداتا
    y_true = df['label'].tolist() # الإجابة الصح (1 = نصب، 0 = آمن)
    y_pred = [] # إجابة التطبيق بتاعنا
    
    for text in df['text']:
        score, level, reasons = analyzer.analyze(text)
        # لو الدرجة 40 أو أكتر، يبقى التطبيق شايفها نصب (1)
        if score >= 40:
            y_pred.append(1)
        else:
            y_pred.append(0)

    # 3. حساب المقاييس العلمية
    precision = precision_score(y_true, y_pred)
    recall = recall_score(y_true, y_pred)
    f1 = f1_score(y_true, y_pred)
    accuracy = accuracy_score(y_true, y_pred)

    # 4. طباعة النتائج
    print("\n📊 --- نتائج التقييم العلمي ---")
    print(f"✅ الدقة العامة (Accuracy): {accuracy * 100:.2f}%")
    print(f"🎯 الإحكام (Precision): {precision * 100:.2f}% (نسبة الرسائل اللي اتقال عليها نصب وهي فعلاً نصب)")
    print(f"📡 الاستدعاء (Recall): {recall * 100:.2f}% (نسبة النصب اللي التطبيق قدر يمسكه من إجمالي النصب)")
    print(f"⚖️ المقياس المتوازن (F1-Score): {f1 * 100:.2f}%")
    print("---------------------------------")

if __name__ == "__main__":
    evaluate_model()