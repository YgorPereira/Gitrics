from typing import Protocol
from uuid import UUID


class TokenIssuer(Protocol):
    def create_token(self, user_id: UUID, secret: str) -> str:
        ...