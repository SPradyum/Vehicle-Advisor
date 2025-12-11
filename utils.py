# utils.py

def format_lakhs(amount):
    """Convert float lakhs to readable string."""
    try:
        return f"{float(amount):.2f} L"
    except:
        return f"{amount} L"

def format_inr(amount):
    """Convert INR into readable string."""
    try:
        amount = float(amount)
        if amount >= 100000:
            return f"{amount/100000:.2f} L"
        return f"{int(amount)} ₹"
    except:
        return str(amount)
