import sqlite3
import os

DB_PATH = "food_ordering.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Create Categories table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            icon TEXT,
            description TEXT
        )
    ''')

    # Create Menu Items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS menu_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category_id INTEGER NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            image_url TEXT NOT NULL,
            is_veg BOOLEAN DEFAULT 1,
            rating REAL DEFAULT 4.5,
            prep_time TEXT DEFAULT '20-30 min',
            calories TEXT DEFAULT '450 kcal',
            is_special BOOLEAN DEFAULT 0,
            is_available BOOLEAN DEFAULT 1,
            FOREIGN KEY (category_id) REFERENCES categories (id)
        )
    ''')

    # Create Orders table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_code TEXT UNIQUE NOT NULL,
            customer_name TEXT NOT NULL,
            customer_phone TEXT NOT NULL,
            customer_email TEXT,
            delivery_address TEXT NOT NULL,
            payment_method TEXT NOT NULL,
            subtotal REAL NOT NULL,
            discount_amount REAL DEFAULT 0,
            delivery_fee REAL DEFAULT 2.99,
            total_amount REAL NOT NULL,
            status TEXT DEFAULT 'Placed',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Create Order Items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            menu_item_id INTEGER NOT NULL,
            item_name TEXT NOT NULL,
            unit_price REAL NOT NULL,
            quantity INTEGER NOT NULL,
            subtotal REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders (id),
            FOREIGN KEY (menu_item_id) REFERENCES menu_items (id)
        )
    ''')

    # Create Coupons table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS coupons (
            code TEXT PRIMARY KEY,
            discount_percent REAL NOT NULL,
            max_discount REAL NOT NULL,
            min_order REAL NOT NULL,
            description TEXT
        )
    ''')

    conn.commit()
    conn.close()
    
    # Seed data if empty
    seed_database()

def seed_database():
    conn = get_connection()
    cursor = conn.cursor()

    # Check if data already exists
    cursor.execute("SELECT COUNT(*) as count FROM categories")
    if cursor.fetchone()['count'] > 0:
        conn.close()
        return

    # Seed Categories
    categories = [
        ("Pizzas", "🍕", "Hand-tossed wood-fired pizzas with artisanal toppings"),
        ("Burgers", "🍔", "Juicy gourmet beef, chicken, and plant-based burgers"),
        ("Sushi & Asian", "🍣", "Fresh hand-rolled sushi, ramen, and Asian delicacies"),
        ("Pastas & Mains", "🍝", "Authentic Italian pasta and chef-crafted main courses"),
        ("Desserts", "🍰", "Decadent cakes, pastries, and sweet treats"),
        ("Beverages", "🥤", "Refreshing handcrafted drinks, juices, and cold brews")
    ]
    cursor.executemany("INSERT INTO categories (name, icon, description) VALUES (?, ?, ?)", categories)

    # Seed Coupons
    coupons = [
        ("WELCOME10", 10.0, 15.0, 20.0, "10% OFF on orders over $20 (Up to $15)"),
        ("SAVER20", 20.0, 25.0, 35.0, "20% OFF on orders over $35 (Up to $25)"),
        ("FEAST50", 15.0, 30.0, 50.0, "15% OFF Big Feast discount on orders over $50")
    ]
    cursor.executemany("INSERT INTO coupons (code, discount_percent, max_discount, min_order, description) VALUES (?, ?, ?, ?, ?)", coupons)

    # Seed Menu Items with Unsplash URLs
    # Category IDs: 1: Pizzas, 2: Burgers, 3: Sushi & Asian, 4: Pastas & Mains, 5: Desserts, 6: Beverages
    items = [
        # Pizzas (Category 1)
        (
            "Neapolitan Margherita Pizza", 1,
            "San Marzano tomatoes, fresh buffalo mozzarella, fragrant basil leaves, and extra virgin olive oil.",
            14.99,
            "https://images.unsplash.com/photo-1604382354936-07c5d9983bd3?auto=format&fit=crop&w=800&q=80",
            1, 4.9, "15-20 min", "780 kcal", 1, 1
        ),
        (
            "Pepperoni & Hot Honey Feast", 1,
            "Crispy double pepperoni, spicy nduja, melted mozzarella, drizzled with chilli honey.",
            17.50,
            "https://images.unsplash.com/photo-1628840042765-356cda07504e?auto=format&fit=crop&w=800&q=80",
            0, 4.8, "20-25 min", "950 kcal", 1, 1
        ),
        (
            "Truffle Mushroom & Wild Herb", 1,
            "Creamy white garlic sauce, wild portobello mushrooms, black truffle oil, and shaved parmesan.",
            16.99,
            "https://images.unsplash.com/photo-1513104890138-7c749659a591?auto=format&fit=crop&w=800&q=80",
            1, 4.7, "15-20 min", "820 kcal", 0, 1
        ),

        # Burgers (Category 2)
        (
            "Classic Angus Cheeseburger", 2,
            "100% Angus beef patty, aged cheddar cheese, crisp lettuce, tomato, pickles, and signature house sauce.",
            12.99,
            "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=800&q=80",
            0, 4.9, "15 min", "680 kcal", 1, 1
        ),
        (
            "Smoky BBQ Bacon Smash Burger", 2,
            "Dual smashed patties, smoked applewood bacon, crispy onion rings, cheddar, and tangy BBQ sauce.",
            14.50,
            "https://images.unsplash.com/photo-1586190848861-99aa4a171e90?auto=format&fit=crop&w=800&q=80",
            0, 4.8, "15-20 min", "890 kcal", 0, 1
        ),
        (
            "Avocado Veggie Delight Burger", 2,
            "Homemade quinoa-chickpea patty, fresh avocado slices, spinach, goat cheese, and garlic aioli.",
            11.99,
            "https://images.unsplash.com/photo-1550547660-d9450f859349?auto=format&fit=crop&w=800&q=80",
            1, 4.6, "15 min", "520 kcal", 0, 1
        ),

        # Sushi & Asian (Category 3)
        (
            "Premium Salmon Nigiri & Roll Combo", 3,
            "8 pcs fresh Atlantic salmon nigiri alongside spicy salmon avocado rolls served with wasabi & ginger.",
            19.99,
            "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?auto=format&fit=crop&w=800&q=80",
            0, 4.9, "20-25 min", "540 kcal", 1, 1
        ),
        (
            "Rainbow Dragon Roll", 3,
            "Crab & cucumber roll topped with tuna, salmon, yellowtail, avocado, and unagi glaze.",
            18.50,
            "https://images.unsplash.com/photo-1611143669185-af224c5e3252?auto=format&fit=crop&w=800&q=80",
            0, 4.8, "20 min", "490 kcal", 0, 1
        ),
        (
            "Tonkotsu Chashu Ramen Bowl", 3,
            "Rich 12-hour pork bone broth, tender chashu pork belly, ajitama egg, bamboo shoots, and scallions.",
            15.99,
            "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?auto=format&fit=crop&w=800&q=80",
            0, 4.9, "15 min", "710 kcal", 1, 1
        ),

        # Pastas & Mains (Category 4)
        (
            "Truffle Fettuccine Alfredo", 4,
            "Handmade fettuccine pasta in rich Parmigiano Reggiano cream sauce topped with black truffle shavings.",
            15.50,
            "https://images.unsplash.com/photo-1621996346565-e3d5d6281292?auto=format&fit=crop&w=800&q=80",
            1, 4.8, "15-20 min", "640 kcal", 1, 1
        ),
        (
            "Pan-Seared Salmon Steak", 4,
            "Crispy skin wild salmon served over garlic herb quinoa, grilled asparagus, and lemon butter sauce.",
            21.99,
            "https://images.unsplash.com/photo-1467003909585-2f8a72700288?auto=format&fit=crop&w=800&q=80",
            0, 4.9, "25 min", "580 kcal", 1, 1
        ),
        (
            "Mediterranean Quinoa Bowl", 4,
            "Warm quinoa, roasted chickpeas, cucumber, cherry tomatoes, Kalamata olives, feta, and tahini dressing.",
            13.25,
            "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=800&q=80",
            1, 4.7, "10-15 min", "430 kcal", 0, 1
        ),

        # Desserts (Category 5)
        (
            "Berry Swirl New York Cheesecake", 5,
            "Velvety cream cheese cake on a graham cracker crust, drizzled with fresh raspberry coulis.",
            7.99,
            "https://images.unsplash.com/photo-1533134242443-d4fd215305ad?auto=format&fit=crop&w=800&q=80",
            1, 4.9, "5 min", "410 kcal", 1, 1
        ),
        (
            "Warm Molten Chocolate Lava Cake", 5,
            "Rich dark chocolate cake with a gooey warm melted center, served with vanilla bean ice cream.",
            8.50,
            "https://images.unsplash.com/photo-1606313564200-e75d5e30476c?auto=format&fit=crop&w=800&q=80",
            1, 4.9, "10 min", "520 kcal", 0, 1
        ),

        # Beverages (Category 6)
        (
            "Tropical Mango Passionfruit Smoothie", 6,
            "Blend of ripe Alphonso mango, fresh passionfruit juice, Greek yogurt, and crushed ice.",
            5.99,
            "https://images.unsplash.com/photo-1553530666-ba11a7da3888?auto=format&fit=crop&w=800&q=80",
            1, 4.8, "5 min", "210 kcal", 0, 1
        ),
        (
            "Cold Brew Iced Vanilla Coffee", 6,
            "18-hour slow steeped organic cold brew coffee infused with Madagascan vanilla and oat milk.",
            4.99,
            "https://images.unsplash.com/photo-1517701604599-bb29b565090c?auto=format&fit=crop&w=800&q=80",
            1, 4.7, "5 min", "140 kcal", 0, 1
        )
    ]

    cursor.executemany('''
        INSERT INTO menu_items 
        (name, category_id, description, price, image_url, is_veg, rating, prep_time, calories, is_special, is_available)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', items)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized and seeded successfully!")
