# database.py
import sqlite3
import os
from datetime import datetime

# Database filename
DB_NAME = "mukuru.db"

# Function to delete existing DB (for clean restart during dev)
def delete_existing_db():
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)
        print(f"Deleted existing database: {DB_NAME}")

# Initialize the database
def init_db():
    # Remove old DB if exists
    delete_existing_db()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Enable foreign key support
    cursor.execute("PRAGMA foreign_keys = ON;")

    print("Creating tables...")

    # 1. USERS TABLE
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT UNIQUE,
            password_hash TEXT DEFAULT 'demo123', -- For demo only
            kurus_balance INTEGER DEFAULT 0,
            tier TEXT DEFAULT 'Bronze', -- Bronze, Silver, Gold
            referral_code TEXT UNIQUE,
            date_joined DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # 2. TRANSACTIONS TABLE
    cursor.execute('''
        CREATE TABLE transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            type TEXT NOT NULL CHECK(type IN ('earned', 'spent')),
            amount_kurus INTEGER NOT NULL,
            description TEXT NOT NULL,
            related_id INTEGER, -- e.g., reward_id or referral_id
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    ''')

    # 3. REWARDS TABLE (Marketplace)
    cursor.execute('''
        CREATE TABLE rewards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            cost_kurus INTEGER NOT NULL,
            category TEXT, -- groceries, airtime, fashion, digital, etc.
            image_url TEXT, -- relative or absolute path
            tier_required TEXT DEFAULT 'Bronze',
            stock INTEGER DEFAULT 999
        )
    ''')

    # 4. REFERRALS TABLE
    cursor.execute('''
        CREATE TABLE referrals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            referrer_id INTEGER NOT NULL,
            referee_code TEXT NOT NULL,
            used BOOLEAN DEFAULT FALSE,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (referrer_id) REFERENCES users(id) ON DELETE CASCADE
        )
    ''')

    # 5. ACHIEVEMENTS (Badges)
    cursor.execute('''
        CREATE TABLE achievements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            badge_icon TEXT, -- e.g., 🎉, ✈️, 🏆
            points_required INTEGER, -- total Kurus earned
            transaction_count INTEGER -- number of sends
        )
    ''')

    # 6. USER_ACHIEVEMENTS (Junction Table)
    cursor.execute('''
        CREATE TABLE user_achievements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            achievement_id INTEGER NOT NULL,
            earned_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            FOREIGN KEY (achievement_id) REFERENCES achievements(id),
            UNIQUE(user_id, achievement_id)
        )
    ''')

    # 7. LEADERBOARD VIEW (Top users by Kurus in last 30 days)
    cursor.execute('''
        CREATE VIEW leaderboard_view AS
        SELECT 
            u.username,
            u.kurus_balance,
            u.tier,
            u.id
        FROM users u
        ORDER BY u.kurus_balance DESC
        LIMIT 10
    ''')

    print("Tables created successfully.")

    # ———————————————————————
    # 🌱 Insert Sample Data
    # ———————————————————————

    print("Inserting sample data...")

    # Users
    cursor.executemany('''INSERT INTO users (username, email, kurus_balance, tier, referral_code)
        VALUES (?, ?, ?, ?, ?)''', [
        ('nomsa_za', 'nomsa@mukuru.com', 1250, 'Silver', 'NOM7X-KURU'),
        ('tendai_zw', 'tendai@mukuru.com', 1800, 'Gold', 'TEN9A-ZULU'),
        ('ama_mz', 'ama@mukuru.com', 320, 'Bronze', 'AMA5Q-MKULU'),
        ('karim_sn', 'karim@mukuru.com', 890, 'Silver', 'KAR3B-NAFES'),
    ])

    # Rewards
    cursor.executemany('''INSERT INTO rewards (name, description, cost_kurus, category, image_url, tier_required, stock)
        VALUES (?, ?, ?, ?, ?, ?, ?)''', [
        ('R100 Spar Voucher', 'Redeem at any Spar store in SA', 500, 'groceries', '/static/rewards/spar.png', 'Bronze', 50),
        ('R200 Checkers Gift Card', 'Digital gift card', 1800, 'groceries', '/static/rewards/checkers.png', 'Silver', 30),
        ('R100 Airtime (Any Network)', 'Instant recharge', 450, 'airtime', '/static/rewards/airtime.png', 'Bronze', 100),
        ('Nike Shoes (Size 8)', 'Pick up at partner store', 5000, 'fashion', '/static/rewards/nike.png', 'Gold', 5),
        ('Digital Sticker Pack: "Money Moves"', 'Send fun stickers in chat', 100, 'digital', '/static/rewards/sticker.png', 'Bronze', 200),
        ('Free Mukuru Transfer', 'Waive one transfer fee', 750, 'service', '/static/rewards/transfer.png', 'Silver', 20),
    ])

    # Transactions for user 1 (nomsa_za)
    cursor.executemany('''INSERT INTO transactions (user_id, type, amount_kurus, description, related_id)
        VALUES (?, ?, ?, ?, ?)''', [
        (1, 'earned', 5, 'Sent R500 to Zimbabwe', None),
        (1, 'earned', 10, 'Referred friend: REF88X', None),
        (1, 'earned', 25, 'Completed Financial Quiz', None),
        (1, 'spent', 500, 'Redeemed Spar R100 voucher', 1),
        (1, 'earned', 3, 'Sent R300 to Malawi', None),
    ])

    # Transactions for user 2 (tendai_zw)
    cursor.executemany('''INSERT INTO transactions (user_id, type, amount_kurus, description)
        VALUES (?, ?, ?, ?)''', [
        (2, 'earned', 10, 'Sent R1000 to Harare'),
        (2, 'earned', 15, 'Sent R1500 to Bulawayo'),
        (2, 'earned', 10, 'Referred two friends'),
        (2, 'spent', 1800, 'Redeemed Checkers R200 card'),
        (2, 'spent', 100, 'Bought digital sticker pack'),
    ])

    # Referrals
    cursor.executemany('''INSERT INTO referrals (referrer_id, referee_code, used)
        VALUES (?, ?, ?)''', [
        (1, 'REF88X', True),
        (2, 'FRI99Y', True),
        (2, 'FRN22Z', True),
    ])

    # Achievements
    cursor.executemany('''INSERT INTO achievements (name, description, badge_icon, points_required, transaction_count)
        VALUES (?, ?, ?, ?, ?)''', [
        ('First Transfer', 'Sent money for the first time', '🚀', 1, 1),
        ('Referral Hero', 'Referred 3 friends', '👥', 30, 3),
        ('Quiz Whiz', 'Completed 3 financial literacy quizzes', '🧠', 50, 3),
        ('Global Sender', 'Sent money to 5 different countries', '✈️', 100, 5),
        ('Gold Member', 'Reached Gold tier', '🥇', 1500, None),
    ])

    # Commit all changes
    conn.commit()
    conn.close()
    print(f"✅ Database '{DB_NAME}' created successfully with sample data!")
    
    
    # Run this once to create the DB
if __name__ == "__main__":
    init_db()