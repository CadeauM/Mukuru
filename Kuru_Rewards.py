import random
import string

# In-memory store for users
users = {}

def generate_referral_code():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

def create_user(username):
    """
    Create user with:
    - Starting balance: 100
    - Points: 0 (unless balance >= 500, then 5 points)
    - Unique referral code
    """
    referral_code = generate_referral_code()
    # Assign points based on starting balance
    points = 0
    if 100 >= 500:
        # Not applicable here since 100 < 500
        pass
    # But if you want to assign points if starting balance >= 500:
    # (for initial balance >= 500, assign 5 points)
    if 100 >= 500:
        points = 5

    # Since starting balance is 100, below 500, points = 0
    # To handle other initial balances (if any), you can check here.
    users[username] = {
        'balance': 100,
        'points': points,
        'referral_code': referral_code
    }
    return {
        'username': username,
        'balance': 100,
        'points': points,
        'referral_code': referral_code
    }

def check_balance(username):
    if username in users:
        return users[username]['balance']
    return None

def calculate_points(balance):
    """
    Calculate points based on balance:
    - 5 points if balance >= 500
    - For every R100 above 500, add 1 point
    - Else, 0 points
    """
    if balance < 500:
        return 0
    else:
        # Calculate how many R100s above 500
        extra = balance - 500
        points = 5 + (extra // 100)
        return points

def send_money(sender, amount):
    """
    Deduct amount, then recalculate points based on new balance.
    """
    if sender not in users:
        return {'status': 'error', 'message': 'User not found'}
    if amount <= 0:
        return {'status': 'error', 'message': 'Amount must be positive'}
    if users[sender]['balance'] < amount:
        return {'status': 'error', 'message': 'Insufficient balance'}
    # Deduct amount
    users[sender]['balance'] -= amount
    # Recalculate points based on new balance
    new_balance = users[sender]['balance']
    new_points = calculate_points(new_balance)
    users[sender]['points'] = new_points
    return {
        'status': 'success',
        'new_balance': new_balance,
        'points': new_points
    }

def refer_friend(user, friend_code):
    for username, data in users.items():
        if data['referral_code'] == friend_code:
            users[user]['points'] += 10
            return {
                'status': 'success',
                'message': 'Referral successful',
                'points': users[user]['points']
            }
    return {'status': 'error', 'message': 'Referral code not found'}