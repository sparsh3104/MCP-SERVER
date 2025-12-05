from config import API_KEYS


class AuthError(Exception):
    """Raised when API key authentication fails."""
    pass


def require_api_key(api_key: str) -> None:
    """Validate the provided API key."""
    if not api_key:
        raise AuthError("Missing api_key")
    if api_key not in API_KEYS:
        raise AuthError("Invalid api_key")
