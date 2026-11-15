from datetime import datetime, timedelta, timezone
from uuid import UUID

import jwt

from app.domain.exceptions import TokenGenerateException


class JWTTokenIssuer: 

    def create_token(self, user_id: UUID, secret: str) -> str:
        if not user_id or not secret:
            raise TokenGenerateException()

        payload = {
                    "sub": str(user_id),
                    "exp": datetime.now(timezone.utc) + timedelta(hours=12),
                }
        
        return jwt.encode(payload, secret, algorithm="HS256")