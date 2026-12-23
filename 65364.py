import streamlit as st
from google import genai

st.set_page_config(page_title="AI ช่วยเรียน & สร้างข้อสอบ ม.4", page_icon="🤖", layout="centered")
st.title("🤖 AI ช่วยเรียน & สร้างข้อสอบ ม.4")

# เชื่อมต่อ Gemini API Key จาก Streamlit Secrets
if "GEMINI_API_KEY" not in st.secrets:
    st.error("ยังไม่ได้ตั้งค่า GEMINI_API_KEY ใน Streamlit Secrets นะครับ กรุณาใส่ API Key ในเมนู Settings → Secrets ก่อนใช้งาน")
    st.stop()

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
MODEL_ID = "gemini-2.5-flash"

# แบ่งเป็น 2 แท็บหลัก: ถาม-ตอบ กับ สร้างข้อสอบ
tab1, tab2 = st.tabs(["💬 ถาม-ตอบกับ AI", "📝 สร้างข้อสอบ (สูงสุด 100 ข้อ)"])

# ================= แท็บที่ 1: ถาม-ตอบ =================
with tab1:
    st.caption("พิมพ์ถามเนื้อหา 5 วิชาหลัก ม.4 (คณิต, วิทย์, อังกฤษ, ไทย, สังคม) หรือเรื่องที่สงสัยได้เลย")

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "สวัสดี! มีโจทย์หรือบทเรียน ม.4 เรื่องไหนที่อยากให้ช่วยอธิบาย พิมพ์ถามมาได้เลยนะ 😊"}
        ]

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("พิมพ์คำถามที่นี่..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("AI กำลังคิดคำตอบ..."):
                system_prompt = (
                    "คุณคือติวเตอร์ AI สำหรับนักเรียนชั้น ม.4 ในประเทศไทย "
                    "ตอบคำถามด้วยภาษาไทยที่เข้าใจง่าย กระชับ เป็นกันเอง และยกตัวอย่างประกอบให้ชัดเจน\n\n"
                    f"คำถามจากนักเรียน: {prompt}"
                )
                response = client.models.generate_content(
                    model=MODEL_ID,
                    contents=system_prompt
                )
                reply = response.text
            st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})

# ================= แท็บที่ 2: สร้างข้อสอบ =================
with tab2:
    st.subheader("สร้างชุดข้อสอบอัตโนมัติด้วย AI")
    col1, col2 = st.columns(2)
    with col1:
        subject = st.selectbox("เลือกวิชา", ["คณิตศาสตร์ ม.4", "วิทยาศาสตร์ ม.4", "ภาษาอังกฤษ ม.4", "ภาษาไทย ม.4", "สังคมศึกษา ม.4"])
    with col2:
        num_q = st.slider("จำนวนข้อสอบ", min_value=5, max_value=100, value=10, step=5)

    topic = st.text_input("ระบุหัวข้อที่ต้องการเน้น (ถ้าไม่ใส่จะสุ่มรวมทั้งวิชา)", placeholder="เช่น เซต, ตรรกศาสตร์, เซลล์, Tenses")

    if st.button("✨ สร้างข้อสอบเลย", type="primary"):
        with st.spinner(f"กำลังให้ AI แต่งข้อสอบ {subject} จำนวน {num_q} ข้อ... (ถ้าเลือกเยอะอาจใช้เวลารอสักครู่นะครับ)"):
            topic_text = f"เน้นเรื่อง '{topic}'" if topic.strip() else "ครอบคลุมเนื้อหาสำคัญระดับชั้น ม.4"
            quiz_prompt = f"""
            จงสร้างข้อสอบปรนัย 4 ตัวเลือก (ก, ข, ค, ง) วิชา {subject} จำนวน {num_q} ข้อ {topic_text}
            รูปแบบการแสดงผล:
            - แสดงโจทย์และตัวเลือกให้ชัดเจน อ่านง่าย
            - ด้านล่างสุดให้แยกส่วนเป็น '### เฉลยและคำอธิบาย' โดยบอกคำตอบที่ถูกต้องพร้อมคำอธิบายสั้นๆ ทุกข้อ
            """
            try:
                response = client.models.generate_content(
                    model=MODEL_ID,
                    contents=quiz_prompt
                )
                st.session_state.generated_quiz = response.text
                st.session_state.quiz_title = f"ข้อสอบ {subject} ({num_q} ข้อ)"
            except Exception as e:
                st.error(f"เกิดข้อผิดพลาดในการสร้างข้อสอบ: {e}")

    if "generated_quiz" in st.session_state:
        st.divider()
        st.markdown(f"## {st.session_state.quiz_title}")
        st.markdown(st.session_state.generated_quiz)
        st.download_button(
            label="📥 ดาวน์โหลดข้อสอบเก็บไว้ (.txt)",
            data=st.session_state.generated_quiz,
            file_name="quiz_m4.txt",
            mime="text/plain"
        )
