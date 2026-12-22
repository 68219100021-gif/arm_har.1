import streamlit as st
from datetime import date

# ตั้งค่าหน้าเว็บไซต์
st.set_page_config(
    page_title="ONLINE HAIR SALON BOOKING",
    page_icon="💈",
    layout="wide"
)

# เก็บข้อมูลการจอง
if "bookings" not in st.session_state:
    st.session_state.bookings = []

# กำหนดราคาแต่ละบริการ
services = {
    "ตัดผมชาย": 100,
    "ตัดผมหญิง": 150,
    "สระผม": 80,
    "ตัดผม + สระผม": 150,
    "ทำสีผม": 500,
    "ดัดผม": 600
}

# รายชื่อช่าง
barbers = [
    "ช่างสมชาย",
    "ช่างสมศักดิ์",
    "ช่างอนันต์"
]

# เวลาให้บริการ
times = [
    "09:00",
    "10:00",
    "11:00",
    "12:00",
    "13:00",
    "14:00",
    "15:00",
    "16:00",
    "17:00"
]

# หัวข้อเว็บไซต์
st.title("💈 ONLINE HAIR SALON BOOKING")
st.subheader("ระบบจองคิวร้านตัดผมออนไลน์")
st.write("ยินดีต้อนรับสู่ร้านตัดผมของเรา")
st.divider()

# แสดงบริการและราคา
st.header("✂️ บริการของร้าน")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("ตัดผมชาย\n\n100 บาท")

with col2:
    st.info("ตัดผมหญิง\n\n150 บาท")

with col3:
    st.info("สระผม\n\n80 บาท")

st.divider()

# แบบฟอร์มจองคิว
st.header("📝 แบบฟอร์มจองคิว")

with st.form("booking_form"):

    name = st.text_input("ชื่อ-นามสกุล")

    phone = st.text_input("เบอร์โทรศัพท์")

    service = st.selectbox(
        "เลือกบริการ",
        list(services.keys())
    )

    barber = st.selectbox(
        "เลือกช่างตัดผม",
        barbers
    )

    booking_date = st.date_input(
        "เลือกวันที่จอง",
        min_value=date.today()
    )

    booking_time = st.selectbox(
        "เลือกเวลาจอง",
        times
    )

    price = services[service]

    st.write(f"💰 ราคาค่าบริการ: {price} บาท")

    submit = st.form_submit_button(
        "ยืนยันการจองคิว",
        use_container_width=True
    )

    if submit:

        if not name.strip():
            st.error("กรุณากรอกชื่อ-นามสกุล")

        elif not phone.isdigit() or len(phone) != 10:
            st.error("กรุณากรอกเบอร์โทรศัพท์ 10 หลัก")

        else:
            # ตรวจสอบคิวซ้ำ
            duplicate = any(
                b["ช่าง"] == barber
                and b["วันที่"] == str(booking_date)
                and b["เวลา"] == booking_time
                for b in st.session_state.bookings
            )

            if duplicate:
                st.error("ขออภัย ช่างคนนี้มีผู้จองเวลานี้แล้ว")

            else:
                booking = {
                    "ชื่อ": name,
                    "เบอร์โทร": phone,
                    "บริการ": service,
                    "ช่าง": barber,
                    "วันที่": str(booking_date),
                    "เวลา": booking_time,
                    "ราคา": price
                }

                st.session_state.bookings.append(booking)

                st.success("🎉 จองคิวสำเร็จแล้ว!")

                st.write("### รายละเอียดการจอง")
                st.write(f"ชื่อ: {name}")
                st.write(f"เบอร์โทร: {phone}")
                st.write(f"บริการ: {service}")
                st.write(f"ช่าง: {barber}")
                st.write(f"วันที่: {booking_date}")
                st.write(f"เวลา: {booking_time}")
                st.write(f"ราคา: {price} บาท")

st.divider()

# แสดงรายการจองคิว
st.header("📋 รายการจองคิวทั้งหมด")

if st.session_state.bookings:

    for i, booking in enumerate(
        st.session_state.bookings, start=1
    ):
        with st.expander(f"รายการจองที่ {i} : {booking['ชื่อ']}"):

            st.write(f"ชื่อ: {booking['ชื่อ']}")
            st.write(f"เบอร์โทร: {booking['เบอร์โทร']}")
            st.write(f"บริการ: {booking['บริการ']}")
            st.write(f"ช่าง: {booking['ช่าง']}")
            st.write(f"วันที่: {booking['วันที่']}")
            st.write(f"เวลา: {booking['เวลา']}")
            st.write(f"ราคา: {booking['ราคา']} บาท")

    st.success(
        f"มีรายการจองทั้งหมด {len(st.session_state.bookings)} คิว"
    )

else:
    st.warning("ยังไม่มีรายการจองคิว")

st.divider()
st.caption("© 2026 ONLINE HAIR SALON BOOKING")
