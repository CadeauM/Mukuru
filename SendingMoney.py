from Kuru_Rewards import send_money

def process_send(sender, amount):
    """
    Process sending money from a user.
    """
    result = send_money(sender, amount)
    if result['status'] == 'success':
        print(f"Successfully sent R{amount} from {sender}.")
        print(f"New balance: R{result['new_balance']}")
        print(f"Total points: {result['points']}")
        print(f"Tier: {result.get('tier', 'N/A')}")
        print(f"Badge: {result.get('badge', 'N/A')}")
    else:
        print(f"Error: {result['message']}")

