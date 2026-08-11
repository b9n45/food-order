import random
import string
from database import get_connection, init_db

# Ensure database is initialized on import
init_db()

def get_categories():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM categories ORDER BY id ASC")
    categories = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return categories

def get_menu_items(category_id=None, search_query=None, is_veg_only=False, sort_by="popular", specials_only=False):
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT m.*, c.name as category_name FROM menu_items m JOIN categories c ON m.category_id = c.id WHERE m.is_available = 1"
    params = []

    if category_id and category_id > 0:
        query += " AND m.category_id = ?"
        params.append(category_id)

    if search_query:
        query += " AND (m.name LIKE ? OR m.description LIKE ?)"
        params.extend([f"%{search_query}%", f"%{search_query}%"])

    if is_veg_only:
        query += " AND m.is_veg = 1"

    if specials_only:
        query += " AND m.is_special = 1"

    if sort_by == "price_low":
        query += " ORDER BY m.price ASC"
    elif sort_by == "price_high":
        query += " ORDER BY m.price DESC"
    elif sort_by == "rating":
        query += " ORDER BY m.rating DESC"
    else: # popular
        query += " ORDER BY m.is_special DESC, m.rating DESC"

    cursor.execute(query, params)
    items = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return items

def get_item_by_id(item_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT m.*, c.name as category_name FROM menu_items m JOIN categories c ON m.category_id = c.id WHERE m.id = ?", (item_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def validate_coupon(coupon_code, subtotal):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM coupons WHERE code = ?", (coupon_code.upper().strip(),))
    coupon = cursor.fetchone()
    conn.close()

    if not coupon:
        return {"valid": False, "message": "Invalid coupon code."}

    coupon = dict(coupon)
    if subtotal < coupon['min_order']:
        return {"valid": False, "message": f"Minimum order for this coupon is ${coupon['min_order']:.2f}"}

    discount = (subtotal * coupon['discount_percent']) / 100.0
    discount = min(discount, coupon['max_discount'])

    return {
        "valid": True,
        "code": coupon['code'],
        "discount_amount": discount,
        "message": f"Applied {coupon['code']} ({coupon['discount_percent']}% OFF, saved ${discount:.2f})!"
    }

def generate_order_code():
    chars = string.ascii_uppercase + string.digits
    return "GB-" + "".join(random.choices(chars, k=6))

def create_order(customer_name, customer_phone, customer_email, delivery_address, payment_method, cart_items, discount_amount=0.0, delivery_fee=2.99):
    if not cart_items:
        return None, "Cart is empty."

    subtotal = sum(item['price'] * item['quantity'] for item in cart_items)
    total_amount = max(0.0, subtotal - discount_amount + delivery_fee)
    order_code = generate_order_code()

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute('''
            INSERT INTO orders 
            (order_code, customer_name, customer_phone, customer_email, delivery_address, payment_method, subtotal, discount_amount, delivery_fee, total_amount, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            order_code, customer_name, customer_phone, customer_email,
            delivery_address, payment_method, subtotal, discount_amount, delivery_fee, total_amount, 'Placed'
        ))

        order_id = cursor.lastrowid

        for item in cart_items:
            item_subtotal = item['price'] * item['quantity']
            cursor.execute('''
                INSERT INTO order_items (order_id, menu_item_id, item_name, unit_price, quantity, subtotal)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (order_id, item['id'], item['name'], item['price'], item['quantity'], item_subtotal))

        conn.commit()
        conn.close()
        return order_code, None
    except Exception as e:
        conn.rollback()
        conn.close()
        return None, str(e)

def get_order_by_code(order_code):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM orders WHERE order_code = ?", (order_code.upper().strip(),))
    order = cursor.fetchone()

    if not order:
        conn.close()
        return None

    order_dict = dict(order)
    cursor.execute("SELECT * FROM order_items WHERE order_id = ?", (order_dict['id'],))
    items = [dict(row) for row in cursor.fetchall()]
    order_dict['items'] = items
    conn.close()
    return order_dict

def get_all_orders(status_filter=None):
    conn = get_connection()
    cursor = conn.cursor()

    if status_filter and status_filter != "All":
        cursor.execute("SELECT * FROM orders WHERE status = ? ORDER BY created_at DESC", (status_filter,))
    else:
        cursor.execute("SELECT * FROM orders ORDER BY created_at DESC")

    orders = [dict(row) for row in cursor.fetchall()]
    for order in orders:
        cursor.execute("SELECT * FROM order_items WHERE order_id = ?", (order['id'],))
        order['items'] = [dict(row) for row in cursor.fetchall()]

    conn.close()
    return orders

def update_order_status(order_id, new_status):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE orders SET status = ? WHERE id = ?", (new_status, order_id))
    conn.commit()
    conn.close()

def add_menu_item(name, category_id, description, price, image_url, is_veg, rating=4.5, prep_time="20 min", calories="500 kcal", is_special=False):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO menu_items (name, category_id, description, price, image_url, is_veg, rating, prep_time, calories, is_special, is_available)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
    ''', (name, category_id, description, price, image_url, 1 if is_veg else 0, rating, prep_time, calories, 1 if is_special else 0))
    conn.commit()
    conn.close()

def toggle_item_availability(item_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE menu_items SET is_available = CASE WHEN is_available = 1 THEN 0 ELSE 1 END WHERE id = ?", (item_id,))
    conn.commit()
    conn.close()
