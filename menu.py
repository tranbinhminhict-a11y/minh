import streamlit as st
import random
import time

# ===== STYLE (FONT + MÀU) =====
page_style = """
<style>
html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

.stApp {
    background-image: url("https://images.unsplash.com/photo-1555396273-367ea4eb4db5");
    background-size: cover;
    color: #fff8e1;
}

/* TITLE */
h1 {
    font-size: 50px !important;
    color: #ffd54f;
    text-align: center;
    text-shadow: 2px 2px 5px black;
}

/* NORMAL TITLE */
h2, h3 {
    color: #ffd54f;
    text-align: center;
    text-shadow: 1px 1px 3px black;
}

/* TEXT */
p, span, label {
    text-shadow: 1px 1px 2px black;
}

/* BIG SPECIAL TEXT */
.big-text {
    font-size: 32px;
    color: #ffeb3b;
    font-weight: bold;
    text-align: center;
    text-shadow: 2px 2px 5px black;
}

/* BUTTON */
div.stButton > button {
    background-color: #ffb300;
    color: black;
    border-radius: 12px;
    font-weight: bold;
    border: 2px solid black;
    font-size: 18px;
    transition: 0.3s;
}
div.stButton > button:hover {
    background-color: #ffa000;
    transform: scale(1.05);
}

/* MULTISELECT */
.stMultiSelect div[data-baseweb="select"] {
    background-color: rgba(0,0,0,0.6);
    border-radius: 12px;
    border: 2px solid #ffd54f;
}

span[data-baseweb="tag"] {
    background-color: #ffca28 !important;
    color: black !important;
    font-weight: bold;
}
</style>
"""
st.markdown(page_style, unsafe_allow_html=True)
st.markdown("""
<audio autoplay loop>
  <source src="https://www.bensound.com/bensound-music/bensound-slowmotion.mp3" type="audio/mp3">
</audio>
""", unsafe_allow_html=True)
# ===== SESSION =====
if "total" not in st.session_state:
    st.session_state.total = 0
if "gift" not in st.session_state:
    st.session_state.gift = None

# ===== TITLE =====
st.title("🍽️ ST RESTAURANT")
st.write("Choose your favorite food")

# ===== MENU =====
appetizer = [
'Bánh mì nướng phô mai (90000 VND)','Súp hành tây Pháp (120000 VND)','Salad Caesar (130000 VND)',
'Gỏi cuốn (85000 VND)','Bánh mì bơ tỏi (90000 VND)','Chả giò chiên (110000 VND)',
'Nem cuốn (100000 VND)','Bánh xếp chiên (110000 VND)','Há cảo hấp (120000 VND)',
'Súp cua (130000 VND)','Súp bí đỏ (100000 VND)','Salad rong biển (110000 VND)',
'Salad trộn dầu giấm (100000 VND)','Bánh mì pate (90000 VND)','Khoai lang chiên (80000 VND)',
'Khoai tây lắc phô mai (90000 VND)','Cánh gà chiên nước mắm (130000 VND)','Gà viên chiên (110000 VND)',
'Phô mai chiên xù (120000 VND)','Mực chiên giòn (140000 VND)','Tôm chiên tempura (150000 VND)',
'Xúc xích chiên (90000 VND)','Bắp xào bơ (80000 VND)','Đậu hũ chiên sả ớt (90000 VND)',
'Trứng cút lộn xào me (100000 VND)'
]

main = [
'Pizza (180000 VND)','Pad Thai (170000 VND)','Steak (280000 VND)','Moussaka (220000 VND)',
'Paella (260000 VND)','Cơm sườn nướng (150000 VND)','Cơm bò lúc lắc (180000 VND)',
'Cơm tấm (140000 VND)','Bún chả (150000 VND)','Bún thịt nướng (150000 VND)',
'Bún riêu (140000 VND)','Hủ tiếu Nam Vang (150000 VND)','Mì xào hải sản (180000 VND)',
'Mì xào bò (170000 VND)','Miến xào cua (200000 VND)','Lẩu thái (300000 VND)',
'Lẩu kim chi (280000 VND)','Lẩu hải sản (320000 VND)','Cá kho tộ (170000 VND)',
'Cá chiên xù (180000 VND)','Thịt kho trứng (150000 VND)','Gà nướng muối ớt (190000 VND)',
'Gà hấp lá chanh (180000 VND)','Bò né (170000 VND)','Bò kho (160000 VND)'
]

dessert = [
'Cheesecake (90000 VND)','Tiramisu (95000 VND)','Panna cotta (90000 VND)',
'Trifle (85000 VND)','Chè đậu xanh (70000 VND)','Chè đậu đỏ (70000 VND)',
'Chè bắp (70000 VND)','Chè thập cẩm (80000 VND)','Chè trôi nước (80000 VND)',
'Rau câu dừa (70000 VND)','Rau câu trái cây (75000 VND)','Sữa chua mít (80000 VND)',
'Sữa chua nếp cẩm (80000 VND)','Chuối nếp nướng (90000 VND)','Bánh da lợn (70000 VND)',
'Bánh ít trần (75000 VND)','Bánh bò (70000 VND)','Bánh tiêu (70000 VND)',
'Bánh cam (70000 VND)','Bánh đúc ngọt (75000 VND)','Trái cây dĩa (90000 VND)',
'Dưa hấu (60000 VND)','Xoài chín (70000 VND)','Thanh long (60000 VND)'
]

# ===== HÀM GIÁ =====
def get_price(item):
    return int(item.split('(')[1].split()[0])

# ===== ĐẶT MÓN =====
st.header("🛒 ORDER")

st.markdown("### 🥗 Khai vị")
options1 = st.multiselect("Chọn món 🍟", appetizer)

st.markdown("### 🍛 Món chính")
options2 = st.multiselect("Chọn món 🍕", main)

st.markdown("### 🍰 Tráng miệng")
options3 = st.multiselect("Chọn món 🍩", dessert)

if st.button("✅ Xác nhận"):
    total = 0
    for i in options1: total += get_price(i)
    for i in options2: total += get_price(i)
    for i in options3: total += get_price(i)

    st.session_state.total = total
    st.session_state.gift = None

    st.toast("🍽️ Đã thêm vào hóa đơn!", icon="🔥")

# ===== THANH TOÁN =====
st.header("💳 PAYMENT")
st.write(f"💰 Total: {st.session_state.total} VND")

# ===== QUAY =====
if st.session_state.total > 200000:
    st.success("🎉 You can spin!")

    if st.button("🎰 Spin now"):
        with st.spinner("Spinning... 🎡"):
            time.sleep(2)

        gift = random.choice(dessert)
        st.session_state.gift = gift

        st.balloons()
        st.snow()

# ===== HIỆN QUÀ =====
if st.session_state.gift:
    st.markdown("## 🎁 Your Gift")
    st.success(st.session_state.gift)

# ===== SIDEBAR =====
with st.sidebar:
    st.title("🍲 Food Images")
    st.image("images.jpg", caption="BBQ")
    st.image("bun-bo-nam-bo-16847360191061617508934.jpg")
    st.image("images (1).jpg")
    st.image("images (2).jpg")
    st.image("images (3).jpg")
    st.image("images (4).jpg")
    st.image("images (5).jpg")