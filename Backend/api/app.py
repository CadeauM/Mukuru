from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)  # Allow React frontend to access API

DB_PATH = os.path.join(os.path.dirname(__file__), '../database/mukuru.db')


# Helper: Query DB
def query_db(query, args=(), one=False):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute(query, args)
    rv = cur.fetchall()
    conn.commit()
    conn.close()
    return (rv[0] if rv else None) if one else rv



# # 🔹 1. Register user
# @app.route('/register', methods=['POST'])
# def register():
#     data = request.json
#     username = data.get('username')
#     if not username:
#         return jsonify({'status': 'error', 'message': 'Username is required'}), 400
#     if username in check_all_users():
#         return jsonify({'status': 'error', 'message': 'Username already exists'}), 400
#     user = create_user(username)
#     return jsonify({'status': 'success', 'user': user})

# 🔹 1. GET User + Balance + Kurus + Tier + History
@app.route('/api/user/<username>')
def get_user(username):
    user = query_db("""
        SELECT username, kurus_balance, tier, referral_code
        FROM users WHERE username = ?
    """, [username], one=True)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404

    history = query_db("""
        SELECT type, amount_kurus, description, timestamp
        FROM transactions
        WHERE user_id = (SELECT id FROM users WHERE username = ?)
        ORDER BY timestamp DESC LIMIT 5
    """, [username])

    return jsonify({
        'user': dict(user),
        'history': [dict(row) for row in history]
    })


# 🔹 2. POST Send Money → Earn Kurus
@app.route('/send', methods=['POST'])
def send():
    data = request.json
    username = data.get('username')
    amount = data.get('amount')
    if not username or amount is None:
        return jsonify({'status': 'error', 'message': 'Valid username and amount are required'}), 400
    user = query_db("SELECT id, kurus_balance FROM users WHERE username = ?", [username], one=True)
    if not user:
        return jsonify({'error': 'User not found'}), 404

    kurus_earned = int(amount // 100)
    new_kurus = user['kurus_balance'] + kurus_earned

    query_db("UPDATE users SET kurus_balance = ? WHERE username = ?", [new_kurus, username])
    query_db("""
        INSERT INTO transactions (user_id, type, amount_kurus, description)
        VALUES (?, 'earned', ?, ?)
    """, [user['id'], kurus_earned, f'Sent R{amount}'])    
    return jsonify({
        'status': 'success',
        'kurus_earned': kurus_earned,
        'total_kurus': new_kurus
    })

# 🔹 2. POST Send Money → Earn Kurus (alternative endpoint)
@app.route('/api/earn', methods=['POST'])
def earn_kurus():
    data = request.json
    username = data.get('username')
    amount = data.get('amount', 100)  # Default to 100 if not provided
    if not username or amount is None:
        return jsonify({'status': 'error', 'message': 'Valid username and amount are required'}), 400
    user = query_db("SELECT id, kurus_balance FROM users WHERE username = ?", [username], one=True)
    if not user:
        return jsonify({'error': 'User not found'}), 404

    kurus_earned = int(amount // 100)
    new_kurus = user['kurus_balance'] + kurus_earned

    query_db("UPDATE users SET kurus_balance = ? WHERE username = ?", [new_kurus, username])
    query_db("""
        INSERT INTO transactions (user_id, type, amount_kurus, description)
        VALUES (?, 'earned', ?, ?)
    """, [user['id'], kurus_earned, f'Sent R{amount}'])
    return jsonify({
        'status': 'success',
        'kurus_earned': kurus_earned,
        'total_kurus': new_kurus
    })

# 🔹 3. POST Send Kurus to Another User (for profile.js)
@app.route('/api/send_kurus', methods=['POST'])
def send_kurus():
    data = request.json
    sender = data.get('sender')
    recipient = data.get('recipient')
    amount = int(data.get('amount', 0))
    if not sender or not recipient or amount <= 0:
        return jsonify({'error': 'Invalid data'}), 400

    sender_user = query_db("SELECT id, kurus_balance FROM users WHERE username = ?", [sender], one=True)
    recipient_user = query_db("SELECT id, kurus_balance FROM users WHERE username = ?", [recipient], one=True)
    if not sender_user or not recipient_user:
        return jsonify({'error': 'User not found'}), 404
    if sender_user['kurus_balance'] < amount:
        return jsonify({'error': 'Insufficient Kurus'}), 400

    # Deduct from sender, add to recipient
    query_db("UPDATE users SET kurus_balance = kurus_balance - ? WHERE username = ?", [amount, sender])
    query_db("UPDATE users SET kurus_balance = kurus_balance + ? WHERE username = ?", [amount, recipient])
    query_db("""
        INSERT INTO transactions (user_id, type, amount_kurus, description)
        VALUES (?, 'sent', ?, ?)
    """, [sender_user['id'], -amount, f'Sent {amount} Kurus to {recipient}'])
    query_db("""
        INSERT INTO transactions (user_id, type, amount_kurus, description)
        VALUES (?, 'received', ?, ?)
    """, [recipient_user['id'], amount, f'Received {amount} Kurus from {sender}'])

    return jsonify({'success': True})

# 🔹 4. GET Dashboard Data (user, leaderboard, transactions, badges)
@app.route('/api/dashboard')
def dashboard():
    username = request.args.get('username')
    user = query_db("SELECT username, kurus_balance, tier FROM users WHERE username = ?", [username], one=True)
    leaderboard = query_db("""
        SELECT username, kurus_balance, tier
        FROM users
        ORDER BY kurus_balance DESC
        LIMIT 10
    """)
    transactions = query_db("""
        SELECT type, amount_kurus, description, timestamp
        FROM transactions
        WHERE user_id = (SELECT id FROM users WHERE username = ?)
        ORDER BY timestamp DESC LIMIT 10
    """, [username])
    badges = query_db("""
        SELECT badge_name, achieved_on
        FROM badges
        WHERE user_id = (SELECT id FROM users WHERE username = ?)
    """, [username])
    return jsonify({
        'user': dict(user) if user else {},
        'leaderboard': [dict(row) for row in leaderboard],
        'transactions': [dict(row) for row in transactions],
        'badges': [dict(row) for row in badges]
    })

# 🔹 5. GET Transactions for a User
@app.route('/api/transactions/<username>')
def get_transactions(username):
    rows = query_db("""
        SELECT type, amount_kurus, description, timestamp
        FROM transactions
        WHERE user_id = (SELECT id FROM users WHERE username = ?)
        ORDER BY timestamp DESC
        LIMIT 50
    """, [username])
    return jsonify([dict(row) for row in rows])

# 🔹 4. GET Rewards
@app.route('/api/rewards')
def get_rewards():
    rows = query_db("SELECT * FROM rewards")
    return jsonify([dict(row) for row in rows])

# 🔹 5. POST Redeem Reward
@app.route('/api/redeem', methods=['POST'])
def redeem_reward():
    data = request.json
    username = data.get('username')
    reward_id = data.get('reward_id')

    user = query_db("SELECT id, kurus_balance FROM users WHERE username = ?", [username], one=True)
    reward = query_db("SELECT name, cost_kurus FROM rewards WHERE id = ?", [reward_id], one=True)

    if not user or not reward:
        return jsonify({'error': 'Invalid user or reward'}), 400

    if user['kurus_balance'] < reward['cost_kurus']:
        return jsonify({'error': 'Not enough Kurus'}), 400

    new_balance = user['kurus_balance'] - reward['cost_kurus']
    query_db("UPDATE users SET kurus_balance = ? WHERE username = ?", [new_balance, username])
    query_db("""
        INSERT INTO transactions (user_id, type, amount_kurus, description, related_id)
        VALUES (?, 'spent', ?, ?, ?)
    """, [user['id'], reward['cost_kurus'], f'Redeemed {reward["name"]}', reward_id])

    return jsonify({
        'status': 'success',
        'message': f'Redeemed {reward["name"]}!',
        'remaining_kurus': new_balance
    })

# 🔹 6. POST Refer a Friend
@app.route('/api/refer', methods=['POST'])
def refer_friend():
    data = request.json
    username = data.get('username')
    code = data.get('referee_code')

    user = query_db("SELECT id, kurus_balance FROM users WHERE username = ?", [username], one=True)
    if not user:
        return jsonify({'error': 'User not found'}), 404

    referral = query_db("SELECT * FROM referrals WHERE referee_code = ? AND used = FALSE", [code], one=True)
    if not referral or referral['referrer_id'] != user['id']:
        return jsonify({'error': 'Invalid or used code'}), 400

    new_kurus = user['kurus_balance'] + 10
    query_db("UPDATE users SET kurus_balance = ? WHERE username = ?", [new_kurus, username])
    query_db("UPDATE referrals SET used = TRUE WHERE referee_code = ?", [code])
    query_db("""
        INSERT INTO transactions (user_id, type, amount_kurus, description)
        VALUES (?, 'earned', 10, 'Referred friend')
    """, [user['id']])

    return jsonify({
        'status': 'success',
        'kurus_earned': 10,
        'total_kurus': new_kurus
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)