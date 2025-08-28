from Kuru_Rewards import users, calculate_points, get_tier_and_badge

def spend_money(username, amount, description=""):
    """
    Deduct amount from user's balance, update points and tier.
    Optionally record a description of the spending.
    """
    if username not in users:
        return {'status': 'error', 'message': 'User not found'}
    if amount <= 0:
        return {'status': 'error', 'message': 'Amount must be positive'}
    if users[username]['balance'] < amount:
        return {'status': 'error', 'message': 'Insufficient balance'}
    
    # Deduct amount
    users[username]['balance'] -= amount

    # Recalculate points based on new balance
    new_points = calculate_points(users[username]['balance'])
    users[username]['kurus_points'] = new_points

    # Update tier/badge
    tier, badge = get_tier_and_badge(users[username]['balance'])
    users[username]['tier'] = tier
    users[username]['badge'] = badge

    # Optional: record transaction history (if you implement it)
    # For now, just return the updated info
    return {
        'status': 'success',
        'balance': users[username]['balance'],
        'points': new_points,
        'tier': tier,
        'badge': badge,
        'description': description
    }
