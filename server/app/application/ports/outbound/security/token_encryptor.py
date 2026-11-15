from typing import Protocol


class TokenEncryptor(Protocol):
    def encrypt(token: str) -> str:
        ...
    
    def decrypt(encrypted_token: str) -> str:
        ...