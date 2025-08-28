from flask import Flask, request, jsonify
from Kuru_Rewards import send_money, create_user, check_balance, refer_friend ,spend_money

app = Flask(__name__)

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    if not username:
        return jsonify({'status': 'error', 'message': 'Username is required'}), 400
    if username in check_all_users():
        return jsonify({'status': 'error', 'message': 'Username already exists'}), 400
    user = create_user(username)
    return jsonify({'status': 'success', 'user': user})

@app.route('/send', methods=['POST'])
def send():
    data = request.json
    sender = data.get('sender')
    amount = data.get('amount')
    if not sender or amount is None:
        return jsonify({'status': 'error', 'message': 'Sender and amount are required'}), 400
    result = send_money(sender, amount)
    return jsonify(result)

@app.route('/balance/<username>', methods=['GET'])
def balance(username):
    user = check_balance(username)
    if user is None:
        return jsonify({'status': 'error', 'message': 'User not found'}), 404
    # Fetch user details directly from your users dict
    user_details = get_user_details(username)
    return jsonify(user_details)

@app.route('/spend', methods=['POST'])
def spend():
    data = request.json
    username = data.get('username')
    amount = data.get('amount')
    description = data.get('description', '')
    result = spend_money(username, amount, description)
    return jsonify(result)

@app.route('/refer', methods=['POST'])
def refer():
    data = request.json
    user = data.get('user')
    code = data.get('code')
    result = refer_friend(user, code)
    return jsonify(result)

def check_all_users():
    # Access your users dict from Kuru_Rewards
    from Kuru_Rewards import users
    return users.keys()

def get_user_details(username):
    from Kuru_Rewards import users
    user = users.get(username)
    if not user:
        return None
    return {
        'balance': user['balance'],
        'kurus_points': user['kurus_points'],
        'referral_code': user['referral_code'],
        'tier': user['tier'],
        'badge': user['badge']
    }

if __name__ == '__main__':
    app.run(debug=True)