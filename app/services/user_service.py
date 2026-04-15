import asyncio
from typing import Optional, Dict

async def create_user_service(email: str, password: str, full_name: Optional[str]) -> Dict:
    
    # Simula operación lenta (ej: DB)
    await asyncio.sleep(2)

    if email == "test@example.com":
        raise ValueError("User already exists")

    return {
        "id": 1,
        "email": email,
        "full_name": full_name
    }