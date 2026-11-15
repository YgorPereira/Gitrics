from typing import Protocol

from app.domain.entities.github_user import GithubUser


class GithubClientPort(Protocol):
    _url: str

    async def get_user_data(self, access_token:str) -> GithubUser:
        ...