from typing import Any, Optional
import httpx

from config.settings import settings
from utils.logger import get_logger

logger = get_logger(__name__)


class SaleorGraphQLClient:
    """Reusable GraphQL client for Saleor API, Integration, and E2E setup."""

    def __init__(self, base_url: str = settings.SALEOR_API_URL, token: Optional[str] = None):
        self.base_url = base_url
        self.token = token
        self._client = httpx.Client(timeout=30.0)

    def _headers(self) -> dict[str, str]:
        headers = {"Content-Type": "application/json"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers

    def execute(self, query: str, variables: Optional[dict[str, Any]] = None) -> dict[str, Any]:
        payload: dict[str, Any] = {"query": query}
        if variables:
            payload["variables"] = variables

        response = self._client.post(self.base_url, json=payload, headers=self._headers())
        response.raise_for_status()
        body = response.json()
        if "errors" in body and body["errors"]:
            logger.warning("GraphQL returned errors: %s", body["errors"])
        return body

    def authenticate(self, email: str, password: str) -> str:
        mutation = """
        mutation TokenCreate($email: String!, $password: String!) {
            tokenCreate(email: $email, password: $password) {
                token
                errors { field message code }
            }
        }
        """
        result = self.execute(mutation, {"email": email, "password": password})
        data = result["data"]["tokenCreate"]
        if data["errors"]:
            raise RuntimeError(f"Authentication failed: {data['errors']}")
        self.token = data["token"]
        return self.token

    def close(self) -> None:
        self._client.close()
