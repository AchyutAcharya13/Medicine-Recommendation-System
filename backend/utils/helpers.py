from datetime import datetime

def format_timestamp() -> str:
    """Returns the current time as an ISO formatted string."""
    return datetime.now().isoformat()
def validate_user_input(user_input: str) -> bool:
    """Basic validation to ensure the input is safe and long enough."""
    if not user_input or len(user_input.strip()) < 3:
        return False
    # You can add more complex safety checks here later
    return True