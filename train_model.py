import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

print("🧠 جاري تدريب موديل الذكاء الاصطناعي (NLP)...")

# 1. تحميل البيانات
df = pd.read_csv('dataset_10k.csv')
X = df['text']
y = df['label']

# 2. تحويل النصوص لأرقام (Vectorization) - هنستخدم حروف بدل كلمات عشان نمسك الفرانكو والأخطاء الإملائية
vectorizer = TfidfVectorizer(analyzer='char_wb', ngram_range=(2, 4))
X_vectorized = vectorizer.fit_transform(X)

# 3. تقسيم البيانات (تدريب واختبار)
X_train, X_test, y_train, y_test = train_test_split(X_vectorized, y, test_size=0.2, random_state=42)

# 4. تدريب الموديل (Logistic Regression)
model = LogisticRegression()
model.fit(X_train, y_train)

# 5. التأكد من دقة الموديل
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print(f"✅ تم تدريب الموديل بنجاح! دقة الموديل: {accuracy * 100:.2f}%")

# 6. حفظ الموديل عشان نستخدمه في التطبيق
joblib.dump(model, 'scam_model.pkl')
joblib.dump(vectorizer, 'vectorizer.pkl')
print("💾 تم حفظ الموديل في ملفات scam_model.pkl و vectorizer.pkl")