from flask import Flask, request, jsonify
from flask_cors import CORS
from quiz_generator import get_website_information , question_generator
import sqlite3
import os

app = Flask(__name__)
CORS(app)  # Allow React frontend to access API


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

# 🔹 3. GET Leaderboard
@app.route('/api/leaderboard')
def leaderboard():
    rows = query_db("""
        SELECT username, kurus_balance, tier
        FROM users
        ORDER BY kurus_balance DESC
        LIMIT 10
    """)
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
# # Previous endpoints (commented out for clarity)



# @app.route('/balance/<username>', methods=['GET'])
# def balance(username):
#     user = check_balance(username)
#     if user is None:
#         return jsonify({'status': 'error', 'message': 'User not found'}), 404
#     # Fetch user details directly from your users dict
#     user_details = get_user_details(username)
#     return jsonify(user_details)

# @app.route('/spend', methods=['POST'])
# def spend():
#     data = request.json
#     username = data.get('username')
#     amount = data.get('amount')
#     description = data.get('description', '')
#     result = spend_money(username, amount, description)
#     return jsonify(result)

# @app.route('/refer', methods=['POST'])
# def refer():
#     data = request.json@app.route('/api/mukuru-quiz', methods=['GET'])
def mukuru_quiz():
    # Fetch website content
    text = get_website_information(url="https://www.mukuru.com/")
    # Generate questions
    questions = question_generator(text, number_questions=5)
    return jsonify({'questions': questions})

#     user = data.get('user')
#     code = data.get('code')
#     result = refer_friend(user, code)
#     return jsonify(result)

# def check_all_users():
#     # Access your users dict from Kuru_Rewards
#     from Kuru_Rewards import users
#     return users.keys()

# def get_user_details(username):
#     from Kuru_Rewards import users
#     user = users.get(username)
#     if not user:
#         return None
#     return {
#         'balance': user['balance'],
#         'kurus_points': user['kurus_points'],
#         'referral_code': user['referral_code'],
#         'tier': user['tier'],
#         'badge': user['badge']
#     }

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)