import streamlit as st

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="College Canteen System",
    layout="wide"
)

# -----------------------------
# PROFESSIONAL UI STYLING
# -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');

html, body, [class*="css"]  {
    font-family: 'Poppins', sans-serif;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 700;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 30px;
}

.card {
    background-color: #ffffff;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.05);
    margin-bottom: 20px;
}

.section-title {
    font-size: 24px;
    font-weight: 600;
    margin-bottom: 20px;
}

.total-box {
    background-color: #f1f3f6;
    padding: 20px;
    border-radius: 12px;
    font-size: 20px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# INVENTORY
# -----------------------------
if "inventory" not in st.session_state:
    st.session_state.inventory = {
        "Idli": {"price": 30, "stock": 50},
        "Dosa": {"price": 40, "stock": 50},
        "Pesarattu": {"price": 45, "stock": 40},
        "Garelu": {"price": 35, "stock": 40},
        "Uggani": {"price": 30, "stock": 30},
        "Sarva Pindi": {"price": 50, "stock": 30},
        "Biryani": {"price": 120, "stock": 60},
        "Pulihora": {"price": 60, "stock": 50},
        "Pappu": {"price": 70, "stock": 40},
        "Gutti Vankaya": {"price": 90, "stock": 35},
        "Natukodi Pulusu": {"price": 180, "stock": 25},
        "Chepala Pulusu": {"price": 170, "stock": 25},
        "Gongura Pachadi": {"price": 40, "stock": 30},
        "Curd Rice": {"price": 50, "stock": 40},
        "Pootharekulu": {"price": 25, "stock": 20},
        "Ariselu": {"price": 30, "stock": 20},
        "Qubani Ka Meetha": {"price": 80, "stock": 25}
    }

if "cart" not in st.session_state:
    st.session_state.cart = {}

# -----------------------------
# HEADER
# -----------------------------
st.markdown('<div class="main-title">🍽 College Canteen</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Modern Online Ordering System</div>', unsafe_allow_html=True)
st.markdown("---")

# -----------------------------
# LAYOUT
# -----------------------------
left, right = st.columns([2,1])

# -----------------------------
# MENU SECTION
# -----------------------------
with left:
    st.markdown('<div class="section-title">📋 Menu</div>', unsafe_allow_html=True)

    for item, details in st.session_state.inventory.items():
        price = details["price"]
        stock = details["stock"]

        st.markdown('<div class="card">', unsafe_allow_html=True)

        col1, col2, col3 = st.columns([3,1,1])

        with col1:
            st.markdown(f"**{item}**")
            st.caption(f"Available: {stock}")

        with col2:
            st.markdown(f"### ₹{price}")

        with col3:
            qty = st.number_input(
                "Qty",
                min_value=1,
                max_value=stock if stock > 0 else 1,
                value=1,
                key=f"qty_{item}",
                label_visibility="collapsed"
            )

            if st.button("Add", key=f"add_{item}"):
                if stock >= qty:
                    st.session_state.cart[item] = st.session_state.cart.get(item, 0) + qty
                    st.success("Added")
                else:
                    st.error("Out of stock")

        st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# CART SECTION
# -----------------------------
with right:
    st.markdown('<div class="section-title">🛒 Cart</div>', unsafe_allow_html=True)

    total = 0

    if st.session_state.cart:
        for item, qty in st.session_state.cart.items():
            price = st.session_state.inventory[item]["price"]
            item_total = price * qty
            total += item_total

            st.markdown(f"""
            <div class="card">
                <b>{item}</b><br>
                Qty: {qty}<br>
                ₹ {item_total}
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="total-box">
            Total: ₹ {total}
        </div>
        """, unsafe_allow_html=True)

        if st.button("Place Order", use_container_width=True):
            for item, qty in st.session_state.cart.items():
                st.session_state.inventory[item]["stock"] -= qty

            st.session_state.cart.clear()
            st.success("Order placed successfully!")
            st.rerun()

    else:
        st.info("Your cart is empty.")

