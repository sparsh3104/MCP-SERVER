import os
from dataclasses import dataclass
from typing import Dict, List
from dotenv import load_dotenv

load_dotenv()


@dataclass
class TenantConfig:
    name: str
    db_host: str
    db_port: int
    db_user: str
    db_password: str
    db_name: str


def get_allowed_api_keys() -> List[str]:
    raw = os.getenv("MCP_API_KEYS", "")
    return [k.strip() for k in raw.split(",") if k.strip()]


def build_tenant_configs() -> Dict[str, TenantConfig]:
    default_host = os.getenv("MYSQL_HOST", "localhost")
    default_port = int(os.getenv("MYSQL_PORT", "3306"))
    default_user = os.getenv("MYSQL_USER", "root")
    default_password = os.getenv("MYSQL_PASSWORD", "")

    tenants: Dict[str, TenantConfig] = {}

    for key, value in os.environ.items():
        if key.startswith("TENANT") and key.endswith("_DB"):
            tenant_id = key[:-3].lower()
            tenants[tenant_id] = TenantConfig(
                name=tenant_id,
                db_host=default_host,
                db_port=default_port,
                db_user=default_user,
                db_password=default_password,
                db_name=value,
            )

    if not tenants:
        tenants["default"] = TenantConfig(
            name="default",
            db_host=default_host,
            db_port=default_port,
            db_user=default_user,
            db_password=default_password,
            db_name=os.getenv("MYSQL_DB", "test"),
        )

    return tenants


HOST = os.getenv("MCP_HOST", "127.0.0.1")
PORT = int(os.getenv("MCP_PORT", "8000"))

API_KEYS = get_allowed_api_keys()
TENANTS = build_tenant_configs()
