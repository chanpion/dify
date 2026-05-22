"""Spring Security SSO Configuration"""

from pydantic import Field
from pydantic_settings import BaseSettings


class SSOConfig(BaseSettings):
    """Spring Security SSO configuration for enterprise integration."""

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8", "extra": "ignore"}

    # Spring Security authentication endpoint URL
    SPRING_SECURITY_AUTH_URL: str = Field(
        default="",
        description="Spring Security authentication endpoint URL (e.g., https://auth.example.com/api/auth/login)",
    )

    # Login identifier type: 'email' or 'username'
    SSO_LOGIN_IDENTIFIER_TYPE: str = Field(
        default="email",
        pattern="^(email|username)$",
        description="Login identifier type: 'email' (use email as username) or 'username' (use separate username field)",
    )

    # Request timeout in seconds
    SPRING_SECURITY_TIMEOUT: int = Field(
        default=60,
        ge=1,
        le=120,
        description="Timeout for SSO authentication requests in seconds",
    )

    # Enable/disable SSO auto-registration
    SSO_AUTO_REGISTER: bool = Field(
        default=True,
        description="Automatically create Dify account if user exists in Spring Security but not in Dify",
    )

    # Default tenant name template (use {name} as placeholder)
    SSO_DEFAULT_TENANT_TEMPLATE: str = Field(
        default="{name}的工作空间",
        description="Template for auto-created tenant names. Use {name} as placeholder for user name",
    )

    # Enable request signature verification (recommended for production)
    SSO_ENABLE_SIGNATURE: bool = Field(
        default=False,
        description="Enable HMAC signature verification for SSO requests",
    )

    # Shared secret for signature verification
    SSO_SIGNATURE_SECRET: str = Field(
        default="",
        description="Shared secret key for HMAC signature generation and verification",
    )

    # Login rate limiting
    SSO_LOGIN_RATE_LIMIT_MAX_ATTEMPTS: int = Field(
        default=10,
        ge=1,
        description="Maximum login attempts before rate limiting",
    )

    SSO_LOGIN_RATE_LIMIT_WINDOW: int = Field(
        default=300,
        ge=60,
        description="Rate limit window in seconds (default: 5 minutes)",
    )

    @property
    def is_enabled(self) -> bool:
        """Check if SSO is enabled."""
        return bool(self.SPRING_SECURITY_AUTH_URL)
