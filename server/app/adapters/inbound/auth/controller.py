from fastapi import Cookie
from fastapi.responses import RedirectResponse

from app.application.use_cases.github_security.github_authenticate import (
    GithubAuthenticateUseCase,
)
from app.application.use_cases.github_security.github_login import GithubLoginUsecase
from server.app.core import settings


class AuthController:
    def __init__(
        self,
        github_login_use_case: GithubLoginUsecase,
        github_authenticate_use_case: GithubAuthenticateUseCase,
    ):
        self._github_login_use_case = github_login_use_case
        self._github_authenticate_use_case = github_authenticate_use_case

    async def login(self) -> RedirectResponse:
        login_auth = self._github_login_use_case.execute()

        response = RedirectResponse(url=login_auth.authorization_url)

        response.set_cookie(
            key="auth_state",
            value=login_auth.state,
            httponly=True,
            max_age=600,
            samesite="lax",
        )

        return response

    async def callback(
        self, code: str, state: str, oauth_state: str | None = Cookie(default=None)
    ):
        auth_token = self._github_authenticate_use_case.execute(
            code, state, oauth_state
        )

        response = RedirectResponse(url=settings.CLIENT_REDIRECT_URL)

        response.set_cookie(
            key="auth_token",
            value=auth_token,
            httponly=True,
            max_age=600,
            samesite="lax",
        )

        response.delete_cookie("auth_state")

        return response
