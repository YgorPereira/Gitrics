from dataclasses import dataclass
from secrets import token_urlsafe

from app.application.ports.outbound.github.github_authenticator import (
    GithubAuthenticatorPort,
)
from server.app.application.ports.outbound.security.token_encryptor import (
    TokenEncryptor,
)


@dataclass
class LoginAuthorizationBody:
    authorization_url = str
    state = str


class GithubLoginUsecase:
    def __init__(
        self,
        token_encryptor: TokenEncryptor,
        github_authenticator: GithubAuthenticatorPort,
    ):
        self._token_encryptor = token_encryptor
        self._github_authenticator = github_authenticator

    def execute(self) -> LoginAuthorizationBody:
        state = token_urlsafe(32)
        url = self._auth.build_authorization_url(state)
        return LoginAuthorizationBody(authorization_url=url, state=state)
