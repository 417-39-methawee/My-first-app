import streamlit as st

st.set_page_config(page_title="แอปพลิเคชันเพื่อการเรียนรู้", page_icon="📚")

st.title("📚 แอปพลิเคชันเพื่อการเรียนรู้")
st.write("เลือกบทเรียนที่ต้องการศึกษา")

# ข้อมูลบทเรียนและคำถาม
data = {
    "คณิตศาสตร์ ม.4": {
        "summary": "**เซต (Sets):** กลุ่มของสิ่งที่สนใจ เขียนแทนด้วยปีกกา { }\n\n**ตรรกศาสตร์:** และ (∧) เป็นจริงเมื่อจริงทั้งคู่, หรือ (∨) เป็นเท็จเมื่อเท็จทั้งคู่",
        "questions": [
            {"q": "ถ้า A = {1, 2, 3} และ B = {2, 3, 4} แล้ว A ∩ B คือข้อใด?", "opts": ["{1, 4}", "{2, 3}", "{1, 2, 3, 4}"], "ans": "{2, 3}", "exp": "อินเตอร์เซกชัน (∩) คือสมาชิกที่ซ้ำกันทั้งสองเซต"},
            {"q": "ถ้า p เป็นจริง และ q เป็นเท็จ ค่าความจริงของ p ∧ q คือข้อใด?", "opts": ["จริง (T)", "เท็จ (F)", "สรุปไม่ได้"], "ans": "เท็จ (F)", "exp": "ตัวเชื่อม 'และ (∧)' จะเป็นจริงเมื่อจริงทั้งคู่เท่านั้น"}
        ]
    },
    "วิทยาศาสตร์ ม.4": {
        "summary": "**หน่วยพื้นฐานของสิ่งมีชีวิต:** เซลล์ (Cell)\n\n**ความเร็วเฉลี่ย:** v = s / t (ระยะทาง ÷ เวลา)",
        "questions": [
            {"q": "ออร์แกเนลล์ใดทำหน้าที่สร้างพลังงานให้แก่เซลล์?", "opts": ["ไมโทคอนเดรีย", "นิวเคลียส", "ไรโบโซม"], "ans": "ไมโทคอนเดรีย", "exp": "ไมโทคอนเดรียเปรียบเสมือนโรงไฟฟ้าของเซลล์"},
            {"q": "รถวิ่งได้ระยะทาง 100 เมตร ในเวลา 10 วินาที มีอัตราเร็วเฉลี่ยเท่าใด?", "opts": ["5 m/s", "10 m/s", "20 m/s"], "ans": "10 m/s", "exp": "ใช้สูตร v = s / t = 100 / 10 = 10 เมตร/วินาที"}
        ]
    },
    "ภาษาอังกฤษ ม.4": {
        "summary": "**Present Simple:** ใช้กับข้อเท็จจริงหรือกิจวัตร (He/She/It กริยาเติม s/es)\n\n**Past Simple:** ใช้กับเหตุการณ์ที่จบแล้วในอดีต (V.2)",
        "questions": [
            {"q": "She ___ to school every day.", "opts": ["go", "goes", "went"], "ans": "goes", "exp": "ประธานเป็นเอกพจน์ (She) และมี every day กริยาจึงเติม es"},
            {"q": "We ___ a movie yesterday.", "opts": ["watch", "watches", "watched"], "ans": "watched", "exp": "มีคำว่า yesterday แสดงถึงอดีต จึงใช้กริยาช่อง 2 (watched)"}
        ]
    }
}

# 1. เลือกบทเรียน
subject = st.selectbox("เลือกโหมด / บทเรียน:", list(data.keys()))

# 2. ถามว่าจะอ่านสรุปก่อนไหม
read_summary = st.checkbox("ต้องการศึกษาเนื้อหา / สรุปก่อนทำแบบทดสอบหรือไม่?")
if read_summary:
    st.info(data[subject]["summary"])

st.divider()

# 3. ทำแบบทดสอบ
st.subheader(f"แบบทดสอบ: {subject}")
score = 0
user_answers = []

for i, item in enumerate(data[subject]["questions"]):
    ans = st.radio(f"ข้อที่ {i+1}: {item['q']}", item["opts"], index=None, key=f"{subject}_{i}")
    user_answers.append((ans, item))

# 4. ตรวจคำตอบและสรุปผล
if st.button("ส่งคำตอบและดูคะแนน", type="primary"):
    for i, (ans, item) in enumerate(user_answers):
        if ans == item["ans"]:
            score += 1
            st.success(f"ข้อที่ {i+1} ถูกต้อง! ({item['exp']})")
        else:
            st.error(f"ข้อที่ {i+1} ยังไม่ถูกต้อง (คำตอบคือ: {item['ans']}) — {item['exp']}")
    
    total = len(data[subject]["questions"])
    st.metric("สรุปผลคะแนน", f"{score} / {total}")
