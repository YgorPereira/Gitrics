from app.application.ports.outbound.github.github_authenticator import (
    GithubAuthenticatorPort,
)
from app.application.ports.outbound.github.github_client import GithubClientPort
from app.application.ports.outbound.security.token_encryptor import TokenEncryptor
from app.application.ports.outbound.security.token_issuer import TokenIssuer

from secrets import compare_digest

from app.domain.exceptions import AuthenticateException
from app.domain.repositories.user_repository import UserRepository
from app.domain.entities.user import User
from app.core import settings


class GithubAuthenticateUseCase:
    def __init__(
        self,
        github_authenticator: GithubAuthenticatorPort,
        github_client: GithubClientPort,
        user_repository: UserRepository,
        token_issuer: TokenIssuer,
        token_encryptor: TokenEncryptor,
    ):
        self._github_authenticator = github_authenticator
        self._github_client = github_client
        self._user_repository = user_repository
        self._token_issuer = token_issuer
        self._token_encryptor = token_encryptor

    async def execute(self, code=str, state=str, state_from_cookie=str) -> str:
        if not state_from_cookie or not compare_digest(state, state_from_cookie):
            raise AuthenticateException("Invalid state.")

        access_token = await self._github_authenticator.authenticate(code)

        github_user = await self._github_client.get_user_data(access_token)
        github_user.access_token = self._token_encryptor.encrypt(access_token)

        application_user = await self._user_repository.create_user(
            User(github_user=github_user)
        )

        return self._token_issuer.create_token(
            application_user.id, settings.JWT_SECRET_KEY
        )
