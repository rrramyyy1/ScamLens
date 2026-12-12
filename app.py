import streamlit as st
import time
import database
from analyzer import analyzer

# 1. إعدادات الصفحة
st.set_page_config(
    page_title="ScamLens | Advanced AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"  # يفتح القائمة تلقائياً
)

# 2. حقن CSS مخصص (بدون إخفاء الشريط العلوي بالكامل عشان السهم يفضل ظاهر)
st.markdown("""
<style>
    /* إخفاء منيو Streamlit والفوتر والـ Deploy بس */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stAppDeployButton {display: none;}
    [data-testid="stToolbar"] {display: none;}
    
    /* نثبت لون سهم القائمة الجانبية عشان يبان */
    [data-testid="collapsedControl"] {
        color: #60a5fa !important;
        background-color: #1e293b !important;
        border-radius: 10px !important;
        padding: 5px !important;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
        color: #e2e8f0;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .stTextArea textarea {
        background-color: rgba(255, 255, 255, 0.05) !important;
        color: #fff !important;
        border: 1px solid #3b82f6 !important;
        border-radius: 15px !important;
        padding: 15px !important;
        box-shadow: 0 0 15px rgba(59, 130, 246, 0.2) !important;
        font-size: 16px !important;
    }
    .stTextArea textarea:focus {
        border-color: #60a5fa !important;
        box-shadow: 0 0 20px rgba(96, 165, 250, 0.4) !important;
    }
    
    .stButton > button {
        background: linear-gradient(90deg, #2563eb, #7c3aed) !important;
        color: white !important;
        border: none !important;
        border-radius: 30px !important;
        padding: 12px 30px !important;
        font-weight: bold !important;
        font-size: 18px !important;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(124, 58, 237, 0.4) !important;
    }
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 20px rgba(124, 58, 237, 0.6) !important;
    }

    .result-card {
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 25px;
        margin-top: 20px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    
    .score-text {
        font-size: 60px;
        font-weight: 900;
        text-align: center;
        margin: 0;
        background: -webkit-linear-gradient(45deg, #60a5fa, #c084fc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .reason-item {
        background: rgba(255, 255, 255, 0.05);
        border-right: 4px solid #60a5fa;
        padding: 10px 15px;
        margin-bottom: 10px;
        border-radius: 8px;
        font-size: 15px;
    }
</style>
""", unsafe_allow_html=True)

# 3. الشريط الجانبي (Admin Dashboard)
st.sidebar.markdown("## 🛡️ ScamLens Admin")
st.sidebar.markdown("---")
password = st.sidebar.text_input("كلمة المرور للدخول", type="password")
if password == "admin123":
    st.sidebar.success("تم تسجيل الدخول بنجاح ✅")
    total, high_risk, recent = database.get_stats()
    st.sidebar.metric("إجمالي الرسائل المفحوصة", total)
    st.sidebar.metric("تهديدات عالية الخطورة", high_risk)
    st.sidebar.markdown("### 🔍 آخر 5 فحوصات:")
    for row in recent:
        st.sidebar.caption(f"⏱ {row[3]} | {row[2]} ({row[1]}/100)")
else:
    st.sidebar.info("💡 أدخل كلمة المرور (admin123) لعرض إحصائيات النظام.")

# 4. الهيدر
st.markdown("""
<div style='text-align: center; margin-bottom: 40px;'>
    <h1 style='font-size: 50px; font-weight: 900; margin-bottom: 0;'>
        🛡️ <span style='color: #60a5fa;'>Scam</span>Lens
    </h1>
    <p style='color: #94a3b8; font-size: 18px; letter-spacing: 2px;'>
        ADVANCED SCAM DETECTION INTELLIGENCE
    </p>
</div>
""", unsafe_allow_html=True)

# 5. تقسيم الشاشة
col1, col2 = st.columns([1, 1.2], gap="large")

with col1:
    st.markdown("### 📩 تحليل النص أو الرابط")
    message = st.text_area(
        "أدخل النص هنا...",
        placeholder="مثال: عاجل جداً! حسابك البنكي سيتم إيقافه...",
        height=200,
        label_visibility="collapsed"
    )
    
    analyze_btn = st.button("🚀 بدء الفحص الذكي")

with col2:
    st.markdown("### 📊 النتائج والتحليل")
    
    if analyze_btn:
        if not message.strip():
            st.warning("⚠️ الرجاء إدخال نص للتحليل.")
        else:
            with st.spinner("🧠 جاري تحليل الأنماط والذكاء الاصطناعي..."):
                time.sleep(1.5)
                score, level, reasons = analyzer.analyze(message)
            
            # تسجيل النتيجة في قاعدة البيانات
            database.log_analysis(message, score, level)
            
            if score >= 70:
                color = "#ef4444"
                status_icon = "🚨"
            elif score >= 40:
                color = "#f59e0b"
                status_icon = "⚠️"
            else:
                color = "#10b981"
                status_icon = "✅"

            html_card = f"""
            <div class="result-card">
                <h4 style="text-align: center; color: #94a3b8; margin-bottom: 5px;">درجة الخطورة</h4>
                <p class="score-text">{score} <span style="font-size: 24px;">/ 100</span></p>
                <h3 style="text-align: center; color: {color}; margin-top: 0;">
                    {status_icon} {level}
                </h3>
                <hr style="border-color: rgba(255,255,255,0.1); margin: 20px 0;">
                <h4 style="color: #e2e8f0;">🔎 أسباب الاشتباه:</h4>
            """
            
            if reasons:
                for reason in reasons:
                    html_card += f"<div class='reason-item'>{reason}</div>"
            else:
                html_card += "<p style='color: #10b981;'>لم يتم اكتشاف أي مؤشرات اشتباه.</p>"
                
            html_card += "</div>"
            
            st.markdown(html_card, unsafe_allow_html=True)
            
            st.caption("⚠️ تنبيه: هذا التحليل يعتمد على أنظمة هجينة (قواعد + ذكاء اصطناعي) ولا يضمن الكشف المطلق.")
    else:
        st.info("👈 في انتظار إدخال النص من القائمة اليسرى لبدء الفحص الذكي...")

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #64748b; font-size: 14px;'>ScamLens © 2026 | Developed by Ahmed Ramy</p>", unsafe_allow_html=True)