import streamlit as st
import pandas as pd
import backend as be
import time
from datetime import datetime

# Set Page Config
st.set_page_config(
    page_title="GourmetBite | Fresh & Fast Food Delivery",
    page_icon="🍕",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom White-Theme CSS Styling
st.markdown("""
<style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    /* Global White Theme Styling */
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        background-color: #FAFAFA !important;
        color: #1E293B;
    }
    
    .stApp {
        background-color: #FAFAFA !important;
    }

    /* Main Container Padding */
    .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 3rem !important;
        max-width: 1280px;
    }

    /* Header & Branding */
    .brand-header {
        background: #FFFFFF;
        padding: 1.25rem 2rem;
        border-radius: 16px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.03);
        border: 1px solid #F1F5F9;
        margin-bottom: 1.5rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }
    
    .brand-title {
        font-size: 1.8rem;
        font-weight: 800;
        color: #E63946;
        margin: 0;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .brand-subtitle {
        color: #64748B;
        font-size: 0.9rem;
        margin-top: 0.2rem;
    }

    /* Hero Banner White Theme */
    .hero-container {
        position: relative;
        background: linear-gradient(135deg, #FFFFFF 0%, #FFF5F5 100%);
        border-radius: 20px;
        padding: 2.5rem 3rem;
        border: 1px solid #FFE3E3;
        box-shadow: 0 10px 30px rgba(230, 57, 70, 0.05);
        margin-bottom: 2rem;
        overflow: hidden;
    }

    .hero-badge {
        display: inline-block;
        background: #FFEBEB;
        color: #E63946;
        font-weight: 700;
        font-size: 0.8rem;
        padding: 0.4rem 1rem;
        border-radius: 50px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 1rem;
    }

    .hero-title {
        font-size: 2.5rem;
        font-weight: 800;
        color: #0F172A;
        line-height: 1.2;
        margin-bottom: 1rem;
    }

    .hero-highlight {
        color: #E63946;
    }

    .hero-desc {
        font-size: 1.1rem;
        color: #475569;
        margin-bottom: 1.5rem;
        max-width: 600px;
    }

    /* Card Component */
    .food-card {
        background: #FFFFFF;
        border-radius: 16px;
        border: 1px solid #F1F5F9;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.03);
        transition: all 0.25s ease-in-out;
        height: 100%;
        display: flex;
        flex-direction: column;
        overflow: hidden;
    }
    
    .food-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 24px rgba(0, 0, 0, 0.08);
        border-color: #FFC9C9;
    }

    .food-img-container {
        position: relative;
        width: 100%;
        height: 190px;
        overflow: hidden;
    }

    .food-img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        transition: transform 0.3s ease;
    }

    .food-card:hover .food-img {
        transform: scale(1.05);
    }

    .diet-badge-veg {
        position: absolute;
        top: 12px;
        left: 12px;
        background: rgba(255, 255, 255, 0.95);
        color: #16A34A;
        border: 1px solid #16A34A;
        font-size: 0.75rem;
        font-weight: 700;
        padding: 2px 8px;
        border-radius: 6px;
        backdrop-filter: blur(4px);
    }

    .diet-badge-nonveg {
        position: absolute;
        top: 12px;
        left: 12px;
        background: rgba(255, 255, 255, 0.95);
        color: #DC2626;
        border: 1px solid #DC2626;
        font-size: 0.75rem;
        font-weight: 700;
        padding: 2px 8px;
        border-radius: 6px;
        backdrop-filter: blur(4px);
    }

    .special-badge {
        position: absolute;
        top: 12px;
        right: 12px;
        background: #E63946;
        color: #FFFFFF;
        font-size: 0.75rem;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 50px;
        box-shadow: 0 2px 6px rgba(230, 57, 70, 0.4);
    }

    .food-content {
        padding: 1.2rem;
        display: flex;
        flex-direction: column;
        flex-grow: 1;
    }

    .food-name {
        font-size: 1.15rem;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 0.4rem;
    }

    .food-desc {
        font-size: 0.85rem;
        color: #64748B;
        line-height: 1.4;
        margin-bottom: 1rem;
        flex-grow: 1;
    }

    .food-meta {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 1rem;
        font-size: 0.825rem;
        color: #475569;
    }

    .food-rating {
        background: #FEF3C7;
        color: #D97706;
        font-weight: 700;
        padding: 2px 8px;
        border-radius: 6px;
    }

    .food-price {
        font-size: 1.3rem;
        font-weight: 800;
        color: #E63946;
    }

    /* Primary Accent Buttons */
    div.stButton > button {
        background-color: #E63946 !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        padding: 0.5rem 1.25rem !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 4px 10px rgba(230, 57, 70, 0.2) !important;
    }
    
    div.stButton > button:hover {
        background-color: #D62828 !important;
        box-shadow: 0 6px 15px rgba(230, 57, 70, 0.35) !important;
        transform: translateY(-1px) !important;
    }

    /* Coupon Container */
    .coupon-box {
        background: #F8FAFC;
        border: 1.5px dashed #CBD5E1;
        padding: 0.85rem 1rem;
        border-radius: 12px;
        margin: 1rem 0;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }

    .coupon-code {
        font-weight: 800;
        color: #E63946;
        letter-spacing: 0.5px;
    }

    /* Order Tracker Progress Bar */
    .tracker-card {
        background: #FFFFFF;
        border-radius: 16px;
        padding: 2rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.04);
        border: 1px solid #F1F5F9;
        margin-bottom: 2rem;
    }

    .step-active {
        color: #E63946;
        font-weight: 700;
    }

    .step-completed {
        color: #16A34A;
        font-weight: 600;
    }

    .step-pending {
        color: #94A3B8;
    }
</style>
""", unsafe_allow_dict_reposts=True, unsafe_allow_html=True)

# Initialize Session State
if 'cart' not in st.session_state:
    st.session_state.cart = {}
if 'applied_coupon' not in st.session_state:
    st.session_state.applied_coupon = None
if 'active_order_code' not in st.session_state:
    st.session_state.active_order_code = None
if 'favorites' not in st.session_state:
    st.session_state.favorites = set()

# Helper Functions
def add_to_cart(item):
    item_id = item['id']
    if item_id in st.session_state.cart:
        st.session_state.cart[item_id]['quantity'] += 1
    else:
        st.session_state.cart[item_id] = {
            'id': item['id'],
            'name': item['name'],
            'price': item['price'],
            'image_url': item['image_url'],
            'is_veg': item['is_veg'],
            'quantity': 1
        }
    st.toast(f"Added {item['name']} to cart! 🛒", icon="✅")

def update_cart_qty(item_id, delta):
    if item_id in st.session_state.cart:
        st.session_state.cart[item_id]['quantity'] += delta
        if st.session_state.cart[item_id]['quantity'] <= 0:
            del st.session_state.cart[item_id]
            st.toast("Item removed from cart.", icon="🗑️")
        st.rerun()

def get_cart_total():
    subtotal = sum(item['price'] * item['quantity'] for item in st.session_state.cart.values())
    discount = 0.0
    if st.session_state.applied_coupon:
        discount = st.session_state.applied_coupon['discount_amount']
    delivery_fee = 2.99 if subtotal > 0 else 0.0
    total = max(0.0, subtotal - discount + delivery_fee)
    return subtotal, discount, delivery_fee, total

# Header Navigation Bar
total_cart_count = sum(item['quantity'] for item in st.session_state.cart.values())

st.markdown(f"""
<div class="brand-header">
    <div>
        <div class="brand-title">🍕 GourmetBite</div>
        <div class="brand-subtitle">Artisanal Food Delivered Fresh & Hot</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Main Navigation Tabs
tabs = st.tabs([
    "🍽️ Explore Menu",
    f"🛒 Cart ({total_cart_count})",
    "📦 Track Order",
    "📜 Order History",
    "⚙️ Admin Dashboard"
])

# ----------------------------------------------------
# TAB 1: MENU & LANDING PAGE
# ----------------------------------------------------
with tabs[0]:
    # Hero Banner
    st.markdown("""
    <div class="hero-container">
        <span class="hero-badge">⚡ Express 25-Min Delivery</span>
        <div class="hero-title">Delicious Gourmet Meals,<br>Delivered <span class="hero-highlight">Hot to Your Door</span></div>
        <div class="hero-desc">Explore hand-crafted pizzas, juicy burgers, fresh sushi rolls, and chef specials prepared with organic fresh ingredients.</div>
    </div>
    """, unsafe_allow_html=True)

    # Category Filter Pills
    categories = be.get_categories()
    cat_options = ["All Items"] + [f"{cat['icon']} {cat['name']}" for cat in categories]
    
    col_search, col_cat, col_sort = st.columns([2, 2, 1.5])
    
    with col_search:
        search_query = st.text_input("🔍 Search dishes, ingredients...", placeholder="e.g. Truffle, Pizza, Burger, Salmon...")
    
    with col_cat:
        selected_cat_str = st.selectbox("🏷️ Filter Category", cat_options)
    
    with col_sort:
        sort_option = st.selectbox("↕️ Sort By", ["Popularity", "Price: Low to High", "Price: High to Low", "Highest Rated"])

    # Toggle options
    col_t1, col_t2, col_t3 = st.columns([1, 1, 3])
    with col_t1:
        is_veg_only = st.checkbox("🥦 Veg Only")
    with col_t2:
        specials_only = st.checkbox("⭐ Chef's Specials")

    # Map Sort key
    sort_key_map = {
        "Popularity": "popular",
        "Price: Low to High": "price_low",
        "Price: High to Low": "price_high",
        "Highest Rated": "rating"
    }

    category_id = None
    if selected_cat_str != "All Items":
        cat_name = selected_cat_str.split(" ", 1)[1]
        for cat in categories:
            if cat['name'] == cat_name:
                category_id = cat['id']
                break

    # Fetch Menu Items
    menu_items = be.get_menu_items(
        category_id=category_id,
        search_query=search_query,
        is_veg_only=is_veg_only,
        sort_by=sort_key_map[sort_option],
        specials_only=specials_only
    )

    st.markdown("---")
    st.subheader(f"🍴 Food Menu ({len(menu_items)} Dishes)")

    if not menu_items:
        st.info("No matching dishes found. Try clearing your search filters!")
    else:
        # Display Menu Grid (3 Columns)
        cols_per_row = 3
        for i in range(0, len(menu_items), cols_per_row):
            cols = st.columns(cols_per_row)
            for j in range(cols_per_row):
                if i + j < len(menu_items):
                    item = menu_items[i + j]
                    with cols[j]:
                        veg_badge = '<span class="diet-badge-veg">🌱 VEG</span>' if item['is_veg'] else '<span class="diet-badge-nonveg">🥩 NON-VEG</span>'
                        special_badge = '<span class="special-badge">🔥 CHEF SPECIAL</span>' if item['is_special'] else ''

                        st.markdown(f"""
                        <div class="food-card">
                            <div class="food-img-container">
                                <img class="food-img" src="{item['image_url']}" alt="{item['name']}">
                                {veg_badge}
                                {special_badge}
                            </div>
                            <div class="food-content">
                                <div class="food-name">{item['name']}</div>
                                <div class="food-desc">{item['description']}</div>
                                <div class="food-meta">
                                    <span class="food-rating">⭐ {item['rating']}</span>
                                    <span>⏱️ {item['prep_time']}</span>
                                    <span>🔥 {item['calories']}</span>
                                </div>
                                <div class="food-price">${item['price']:.2f}</div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Add to Cart Button
                        if st.button(f"➕ Add ${item['price']:.2f}", key=f"add_btn_{item['id']}", use_container_width=True):
                            add_to_cart(item)

# ----------------------------------------------------
# TAB 2: CART & CHECKOUT
# ----------------------------------------------------
with tabs[1]:
    st.header("🛒 Shopping Cart & Checkout")
    
    if not st.session_state.cart:
        st.info("Your shopping cart is currently empty. Explore our delicious menu and add your favorite dishes!")
    else:
        col_cart_left, col_cart_right = st.columns([1.6, 1])
        
        with col_cart_left:
            st.subheader("Items in Your Bag")
            
            for item_id, item in list(st.session_state.cart.items()):
                c_img, c_info, c_qty, c_sub = st.columns([1, 2.5, 1.5, 1])
                
                with c_img:
                    st.image(item['image_url'], use_container_width=True)
                
                with c_info:
                    st.markdown(f"**{item['name']}**")
                    st.caption(f"${item['price']:.2f} each")
                
                with c_qty:
                    q_col1, q_col2, q_col3 = st.columns([1, 1, 1])
                    with q_col1:
                        if st.button("➖", key=f"dec_{item_id}"):
                            update_cart_qty(item_id, -1)
                    with q_col2:
                        st.markdown(f"<div style='text-align: center; font-weight: 700; margin-top: 5px;'>{item['quantity']}</div>", unsafe_allow_html=True)
                    with q_col3:
                        if st.button("➕", key=f"inc_{item_id}"):
                            update_cart_qty(item_id, 1)
                
                with c_sub:
                    sub_total_item = item['price'] * item['quantity']
                    st.markdown(f"**${sub_total_item:.2f}**")
                
                st.divider()

            # Coupon Code Input
            st.subheader("🎟️ Apply Promo Coupon")
            c_input, c_btn = st.columns([2.5, 1])
            with c_input:
                coupon_code_input = st.text_input("Enter coupon code", placeholder="WELCOME10, SAVER20, FEAST50", label_visibility="collapsed")
            with c_btn:
                if st.button("Apply Code", use_container_width=True):
                    subtotal, _, _, _ = get_cart_total()
                    res = be.validate_coupon(coupon_code_input, subtotal)
                    if res['valid']:
                        st.session_state.applied_coupon = res
                        st.success(res['message'])
                        st.rerun()
                    else:
                        st.error(res['message'])
            
            if st.session_state.applied_coupon:
                st.info(f"Active Coupon: **{st.session_state.applied_coupon['code']}** (-${st.session_state.applied_coupon['discount_amount']:.2f})")
                if st.button("Remove Coupon"):
                    st.session_state.applied_coupon = None
                    st.rerun()

        with col_cart_right:
            st.subheader("📋 Order Summary")
            subtotal, discount, delivery_fee, total = get_cart_total()

            st.markdown(f"""
            <div style="background: #FFFFFF; padding: 1.5rem; border-radius: 16px; border: 1px solid #F1F5F9; box-shadow: 0 4px 12px rgba(0,0,0,0.03);">
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                    <span>Subtotal</span>
                    <span>${subtotal:.2f}</span>
                </div>
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem; color: #16A34A;">
                    <span>Discount</span>
                    <span>-${discount:.2f}</span>
                </div>
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.8rem;">
                    <span>Delivery Fee</span>
                    <span>${delivery_fee:.2f}</span>
                </div>
                <hr style="margin: 0.5rem 0;">
                <div style="display: flex; justify-content: space-between; font-size: 1.3rem; font-weight: 800; color: #E63946;">
                    <span>Total Amount</span>
                    <span>${total:.2f}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("---")
            st.subheader("🚚 Delivery Details")
            
            with st.form("checkout_form"):
                c_name = st.text_input("Full Name *", placeholder="John Doe")
                c_phone = st.text_input("Phone Number *", placeholder="+1 (555) 019-2834")
                c_email = st.text_input("Email Address", placeholder="john@example.com")
                c_addr = st.text_area("Delivery Address *", placeholder="123 Main Street, Apt 4B, New York, NY 10001")
                pay_method = st.radio("Payment Method", ["💳 Credit/Debit Card", "📱 UPI / Instant Pay", "💵 Cash on Delivery"])

                submit_order = st.form_submit_button("🚀 Place Order Now", use_container_width=True)

                if submit_order:
                    if not c_name or not c_phone or not c_addr:
                        st.error("Please fill in all required delivery fields!")
                    else:
                        cart_items_list = list(st.session_state.cart.values())
                        order_code, err = be.create_order(
                            customer_name=c_name,
                            customer_phone=c_phone,
                            customer_email=c_email,
                            delivery_address=c_addr,
                            payment_method=pay_method,
                            cart_items=cart_items_list,
                            discount_amount=discount,
                            delivery_fee=delivery_fee
                        )
                        if err:
                            st.error(f"Failed to place order: {err}")
                        else:
                            st.session_state.cart = {}
                            st.session_state.applied_coupon = None
                            st.session_state.active_order_code = order_code
                            st.success(f"🎉 Order Placed Successfully! Your Order ID is **{order_code}**")
                            st.rerun()

# ----------------------------------------------------
# TAB 3: LIVE ORDER TRACKER
# ----------------------------------------------------
with tabs[2]:
    st.header("📦 Live Order Tracking")
    
    col_t_search, col_t_btn = st.columns([3, 1])
    with col_t_search:
        order_code_input = st.text_input(
            "Enter Order ID",
            value=st.session_state.active_order_code if st.session_state.active_order_code else "",
            placeholder="e.g. GB-A1B2C3",
            label_visibility="collapsed"
        )
    with col_t_btn:
        track_btn = st.button("Track Order", use_container_width=True)

    target_code = order_code_input if order_code_input else st.session_state.active_order_code

    if target_code:
        order = be.get_order_by_code(target_code)
        if not order:
            st.error(f"No order found with ID '{target_code}'. Please check your order code.")
        else:
            # Order Status Progress Bar
            status_stages = ["Placed", "Preparing", "Out for Delivery", "Delivered"]
            curr_status = order['status']
            
            try:
                curr_idx = status_stages.index(curr_status)
            except ValueError:
                curr_idx = 0

            progress_val = (curr_idx + 1) / len(status_stages)

            st.markdown(f"""
            <div class="tracker-card">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
                    <div>
                        <h3 style="margin: 0; color: #0F172A;">Order #{order['order_code']}</h3>
                        <p style="margin: 0; color: #64748B; font-size: 0.9rem;">Placed at {order['created_at']}</p>
                    </div>
                    <div style="background: #FFEBEB; color: #E63946; font-weight: 800; padding: 0.5rem 1.2rem; border-radius: 50px;">
                        Status: {order['status']}
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.progress(progress_val)

            # Stage Indicators
            st_cols = st.columns(4)
            labels = ["1️⃣ Order Placed", "2️⃣ Preparing 👨‍🍳", "3️⃣ Out for Delivery 🛵", "4️⃣ Delivered 🎉"]
            for idx, label in enumerate(labels):
                with st_cols[idx]:
                    if idx < curr_idx:
                        st.markdown(f"<p class='step-completed'>✔ {label}</p>", unsafe_allow_html=True)
                    elif idx == curr_idx:
                        st.markdown(f"<p class='step-active'>▶ {label}</p>", unsafe_allow_html=True)
                    else:
                        st.markdown(f"<p class='step-pending'>⚪ {label}</p>", unsafe_allow_html=True)

            st.divider()
            
            col_det1, col_det2 = st.columns([1.5, 1])
            with col_det1:
                st.subheader("📦 Order Receipt Items")
                items_df = pd.DataFrame(order['items'])
                items_df = items_df.rename(columns={
                    "item_name": "Item Name",
                    "unit_price": "Price ($)",
                    "quantity": "Qty",
                    "subtotal": "Subtotal ($)"
                })
                st.dataframe(items_df[["Item Name", "Price ($)", "Qty", "Subtotal ($)"]], use_container_width=True, hide_index=True)

            with col_det2:
                st.subheader("📍 Delivery Address")
                st.write(f"**Customer Name:** {order['customer_name']}")
                st.write(f"**Phone:** {order['customer_phone']}")
                st.write(f"**Address:** {order['delivery_address']}")
                st.write(f"**Payment:** {order['payment_method']}")
                st.divider()
                st.write(f"**Subtotal:** ${order['subtotal']:.2f}")
                st.write(f"**Discount:** -${order['discount_amount']:.2f}")
                st.write(f"**Delivery Fee:** ${order['delivery_fee']:.2f}")
                st.markdown(f"### **Total Paid: ${order['total_amount']:.2f}**")
    else:
        st.info("Enter your Order ID above or place an order to track live delivery updates!")

# ----------------------------------------------------
# TAB 4: ORDER HISTORY
# ----------------------------------------------------
with tabs[3]:
    st.header("📜 Past Orders")
    all_orders = be.get_all_orders()

    if not all_orders:
        st.info("No orders placed yet.")
    else:
        for ord_data in all_orders:
            with st.expander(f"Order #{ord_data['order_code']} - ${ord_data['total_amount']:.2f} ({ord_data['status']}) - {ord_data['created_at']}"):
                st.write(f"**Customer:** {ord_data['customer_name']} ({ord_data['customer_phone']})")
                st.write(f"**Address:** {ord_data['delivery_address']}")
                st.write(f"**Payment Method:** {ord_data['payment_method']}")
                
                h_df = pd.DataFrame(ord_data['items'])
                if not h_df.empty:
                    st.dataframe(h_df[["item_name", "unit_price", "quantity", "subtotal"]], hide_index=True, use_container_width=True)
                
                if st.button("🔄 Track This Order", key=f"track_{ord_data['order_code']}"):
                    st.session_state.active_order_code = ord_data['order_code']
                    st.toast(f"Tracking order #{ord_data['order_code']}")

# ----------------------------------------------------
# TAB 5: ADMIN DASHBOARD
# ----------------------------------------------------
with tabs[4]:
    st.header("⚙️ Restaurant Admin Portal")
    
    admin_action = st.radio("Select Admin View", ["📊 Business Overview", "📦 Manage Live Orders", "➕ Add New Menu Item"], horizontal=True)

    if admin_action == "📊 Business Overview":
        orders_list = be.get_all_orders()
        total_revenue = sum(o['total_amount'] for o in orders_list)
        total_orders_count = len(orders_list)
        avg_order = (total_revenue / total_orders_count) if total_orders_count > 0 else 0.0

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Total Revenue", f"${total_revenue:.2f}")
        m2.metric("Total Orders", f"{total_orders_count}")
        m3.metric("Avg Order Value", f"${avg_order:.2f}")
        m4.metric("Active Coupons", "3 Active")

        st.divider()
        st.subheader("Sales Breakdown")
        if orders_list:
            df_orders = pd.DataFrame(orders_list)
            st.bar_chart(df_orders, x="status", y="total_amount")

    elif admin_action == "📦 Manage Live Orders":
        st.subheader("Incoming Customer Orders")
        status_filter = st.selectbox("Filter Status", ["All", "Placed", "Preparing", "Out for Delivery", "Delivered"])
        orders = be.get_all_orders(status_filter=status_filter)

        if not orders:
            st.info("No orders found for this status.")
        else:
            for o in orders:
                col_o1, col_o2, col_o3 = st.columns([2, 2, 1.5])
                with col_o1:
                    st.markdown(f"**Order #{o['order_code']}** - ${o['total_amount']:.2f}")
                    st.caption(f"Customer: {o['customer_name']} | {o['created_at']}")
                with col_o2:
                    new_st = st.selectbox(
                        "Status",
                        ["Placed", "Preparing", "Out for Delivery", "Delivered"],
                        index=["Placed", "Preparing", "Out for Delivery", "Delivered"].index(o['status']),
                        key=f"status_select_{o['id']}"
                    )
                with col_o3:
                    if st.button("Update Status", key=f"upd_btn_{o['id']}"):
                        be.update_order_status(o['id'], new_st)
                        st.toast(f"Updated status of #{o['order_code']} to {new_st}")
                        st.rerun()
                st.divider()

    elif admin_action == "➕ Add New Menu Item":
        st.subheader("Add a New Dish to Menu")
        categories_list = be.get_categories()
        cat_dict = {cat['name']: cat['id'] for cat in categories_list}

        with st.form("add_item_form"):
            new_name = st.text_input("Dish Name *")
            new_cat = st.selectbox("Category *", list(cat_dict.keys()))
            new_desc = st.text_area("Description *")
            new_price = st.number_input("Price ($) *", min_value=0.5, value=12.99, step=0.5)
            new_img = st.text_input("Unsplash Image URL *", value="https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=800&q=80")
            new_is_veg = st.checkbox("Vegetarian 🌱", value=True)
            new_special = st.checkbox("Chef's Special ⭐", value=False)
            new_prep = st.text_input("Preparation Time", value="20 min")
            
            submit_dish = st.form_submit_button("➕ Add Dish to Menu")
            if submit_dish:
                if not new_name or not new_desc or not new_img:
                    st.error("Please fill in all mandatory fields!")
                else:
                    be.add_menu_item(
                        name=new_name,
                        category_id=cat_dict[new_cat],
                        description=new_desc,
                        price=new_price,
                        image_url=new_img,
                        is_veg=new_is_veg,
                        is_special=new_special,
                        prep_time=new_prep
                    )
                    st.success(f"Added {new_name} to menu successfully!")
