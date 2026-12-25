import time
from typing import Optional, Dict

# Demo in-memory session manager
SESSIONS: Dict[str, Dict] = {}

def create_access_token(username: str, role: str = "Lead Data Scientist") -> str:
    token = f"nova_token_{int(time.time())}_{username}"
    SESSIONS[token] = {
        "username": username,
        "role": role,
        "logged_in_at": time.strftime("%Y-%m-%d %H:%M:%S")
    }
    return token

def verify_token(token: Optional[str]) -> Optional[Dict]:
    if not token:
        return None
    return SESSIONS.get(token)
