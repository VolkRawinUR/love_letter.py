import streamlit as st

# ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="Love Letter", page_icon="❤️")

# สร้าง State สำหรับเก็บลำดับข้อความการปฏิเสธ
if 'no_count' not in st.session_state:
    st.session_state.no_count = 0

# รายการข้อความเมื่อกด No (ถอดแบบมาจากคลิป)
no_messages = [
    "ไม่",
    "แน่ใจเหรอ?",
    "แน่ใจจริงๆเหรอ?",
    "คิดอีกทีสิ!",
    "โอกาสสุดท้ายแล้ว!",
    "ไม่จริงเหรอ?",
    "คุณอาจจะเสียใจทีหลังนะ!",
    "คิดดูอีกทีสิ!",
    "แน่ใจจริงๆเหรอ?",
    "นี่อาจจะเป็นความผิดพลาดก็ได้!",
    "เห็นใจฉันหน่อยสิ!",
    "อย่าใจร้ายนักสิ!",
    "เปลี่ยนใจแล้วเหรอ?",
    "ไม่คิดจะคิดใหม่บ้างเหรอ?",
    "นี่คือคำตอบสุดท้ายของคุณแล้วเหรอ?",
    "คุณกำลังทำให้ฉันใจสลาย ;("
]
def increase_no():
    st.session_state.no_count += 1

# แสดงผลหน้าเว็บ
st.title("รักเค้าไหมคะ? 🌹")

# รูปแสดงตอนเริ่ม หรือ เมื่อโดนปฏิเสธ
if st.session_state.no_count == 0:
    st.image("https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExZmw2M296cGFleHp6ZmxkZnJqMDdpZmlqdGlwdHY0eGo2cXJrMTcxNSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/37ZYrFMlFkd0rTzO4Y/giphy.gif", width=250) # ใส่ลิงก์ใหม่ที่ใช้งานได้
else:
    st.image("https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExNjljaHhxaWx3cmxsZmltYXRmN2N2OWJheDEwNjlneWVjYTF5Njd4cSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/98MaHVwJOmWMz4cz1K/giphy.gif", width=250) # ใส่ลิงก์ใหม่ที่แสดงอาการเศร้า

# คำนวณขนาดปุ่ม Yes (ยิ่งกด No ยิ่งใหญ่)
yes_button_size = 1 + (st.session_state.no_count * 0.5)

col1, col2 = st.columns([1, 1])

with col1:
    # ปุ่ม Yes
    if st.button("Yes", key="yes_btn", use_container_width=True):
        st.balloons()
        st.success("เค้ารักที่รักที่สุดในโลกเลยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยยย!!! ❤️🥰")
        st.image("https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExcDJ0YzJ1dGp3aDEwMGVnYmxva29vdGNtbW04cDQyY3czMW9iZW40YSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/1JmGiBtqTuehfYxuy9/giphy.gif", width=250) # รูปฉลองเมื่อตกลง
        st.stop()

with col2:
    # ปุ่ม No
    current_no_text = no_messages[min(st.session_state.no_count, len(no_messages)-1)]
    st.button(current_no_text, on_click=increase_no, type="primary")

# ใช้ CSS เพื่อขยายปุ่ม Yes ตามจำนวนครั้งที่กด No
st.markdown(f"""
    <style>
    div.stButton > button:first-child {{
        font-size: {yes_button_size}rem !important;
        padding: {yes_button_size * 10}px !important;
    }}
    </style>
    """, unsafe_allow_html=True)