import random
import string

# data store for users
users = {}

def generate_referral_code():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

def create_user(username):
    """
    Create user with:
    - Starting balance: 100
    - Assign tier based on balance
    - Points: 0 (unless balance >= 500, then 5 points)
    - Unique referral code
    """
    referral_code = generate_referral_code()
    starting_balance = 100
    points = 0
    if starting_balance >= 500:
        points = 5
    tier, badge = get_tier_and_badge(starting_balance)
    users[username] = {
        'balance': starting_balance,
        'kurus_points': points,
        'referral_code': referral_code,
        'tier': tier,
        'badge': badge
    }
    return users[username]


def get_tier_and_badge(balance):
    """Determine tier and badge based on balance."""
    if balance >= 1500:
        return 'Max', 'Gold'
    elif balance >= 500:
        return 'Core', 'Silver'
    else:
        return 'Lite', 'Bronze'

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
    Deduct amount, update points and tier based on new balance.
    """
    if sender not in users:
        return {'status': 'error', 'message': 'User not found'}
    if amount <= 0:
        return {'status': 'error', 'message': 'Amount must be positive'}
    if users[sender]['balance'] < amount:
        return {'status': 'error', 'message': 'Insufficient balance'}
    
    # Deduct amount
    users[sender]['balance'] -= amount
    new_balance = users[sender]['balance']
    
    # Update points based on new balance
    new_points = calculate_points(new_balance)
    users[sender]['kurus_points'] = new_points

    # Update tier and badge based on new balance
    tier, badge = get_tier_and_badge(new_balance)
    users[sender]['tier'] = tier
    users[sender]['badge'] = badge

    return {
        'status': 'success',
        'new_balance': new_balance,
        'points': new_points,
        'tier': tier,
        'badge': badge
    }

def spend_money(username, amount, description=""):
    if username not in users:
        return {'status': 'error', 'message': 'User not found'}
    if amount <= 0:
        return {'status': 'error', 'message': 'Amount must be positive'}
    if users[username]['balance'] < amount:
        return {'status': 'error', 'message': 'Insufficient balance'}
    users[username]['balance'] -= amount
    new_balance = users[username]['balance']
    new_points = calculate_points(new_balance)
    users[username]['kurus_points'] = new_points
    tier, badge = get_tier_and_badge(new_balance)
    users[username]['tier'] = tier
    users[username]['badge'] = badge
    return {
        'status': 'success',
        'new_balance': new_balance,
        'points': new_points,
        'tier': tier,
        'badge': badge
    }

def refer_friend(user, friend_code):
    """
    Add 10 points if referral code matches.
    """
    for username, data in users.items():
        if data['referral_code'] == friend_code:
            users[user]['points'] += 10
            return {
                'status': 'success',
                'message': 'Referral successful',
                'points': users[user]['kurus_points']
            }
    return {'status': 'error', 'message': 'Referral code not found'}