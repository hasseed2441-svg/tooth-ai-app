import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="AI Tooth-Movement System", layout="wide")

st.title("🦷 نظام قياس حركة الأسنان بالذكاء الاصطناعي")
st.caption("متابعة تقويم الأسنان عن بُعد وتحليل الإزاحة والدوران ثلاثي الأبعاد")

st.sidebar.header("إعدادات الحالة")
case = st.sidebar.selectbox(
    "اختر حالة متابعة:",
    ["الحالة 1: اصطفاف القواطع العلوية", "الحالة 2: إغلاق فراغات الأنياب", "الحالة 3: توسع القوس السني"]
)

planned_default = st.sidebar.slider("الحركة المخططة لكل سن (mm)", 0.5, 3.0, 1.5, 0.1)

if case == "الحالة 1: اصطفاف القواطع العلوية":
    teeth = ["12 (رباعية يمنى)", "11 (ثنية يمنى)", "21 (ثنية يسرى)", "22 (رباعية يسرى)"]
    disp = [1.10, 1.45, 1.38, 0.95]
    rot = [4.2, 5.1, 4.8, 3.5]
elif case == "الحالة 2: إغلاق فراغات الأنياب":
    teeth = ["13 (ناب أيمن)", "12 (رباعية يمنى)", "22 (رباعية يسرى)", "23 (ناب أيسر)"]
    disp = [1.65, 0.70, 0.65, 1.50]
    rot = [6.0, 2.4, 2.1, 5.5]
else:
    teeth = ["15 (ضاحكة ثانية يمنى)", "14 (ضاحكة أولى يمنى)", "24 (ضاحكة أولى يسرى)", "25 (ضاحكة ثانية يسرى)"]
    disp = [1.20, 1.35, 1.30, 1.15]
    rot = [3.0, 3.8, 3.6, 2.9]

rows = []
for t, d, r in zip(teeth, disp, rot):
    prog = min(round((d / planned_default) * 100, 1), 120.0)
    status = "ممتاز" if prog >= 75 else ("يحتاج متابعة" if prog >= 45 else "تأخر في الحركة")
    rows.append({
        "رقم السن (FDI)": t,
        "الإزاحة (mm)": d,
        "الدوران (درجة)": r,
        "المخطط (mm)": planned_default,
        "نسبة الإنجاز (%)": prog,
        "حالة المتابعة": status
    })

df = pd.DataFrame(rows)

c1, c2, c3 = st.columns(3)
c1.metric("متوسط الإزاحة", f"{df['الإزاحة (mm)'].mean():.2f} mm")
c2.metric("أعلى إزاحة", f"{df['الإزاحة (mm)'].max():.2f} mm")
c3.metric("متوسط الإنجاز", f"{df['نسبة الإنجاز (%)'].mean():.1f}%")

st.subheader("📊 جدول القياسات والمتابعة عن بُعد")
st.dataframe(df, use_container_width=True)

fig = go.Figure(data=[
    go.Bar(name="الإزاحة الفعلية (mm)", x=df["رقم السن (FDI)"], y=df["الإزاحة (mm)"]),
    go.Bar(name="الحركة المخططة (mm)", x=df["رقم السن (FDI)"], y=df["المخطط (mm)"])
])
fig.update_layout(barmode="group", height=360, title="مقارنة الحركة الفعلية بالمخططة")
st.plotly_chart(fig, use_container_width=True)

st.download_button(
    "📥 تحميل التقرير (CSV)",
    df.to_csv(index=False).encode("utf-8-sig"),
    file_name="tooth_movement_report.csv",
    mime="text/csv"
)
