from typing import Any, Dict, List
import pymysql

from config import TENANTS
from auth import AuthError


class TenantNotFoundError(Exception):
    """Raised when tenant_id is not configured."""
    pass


def get_tenant_config(tenant_id: str):
    cfg = TENANTS.get(tenant_id)
    if not cfg:
        raise TenantNotFoundError(f"Unknown tenant_id: {tenant_id}")
    return cfg


def get_connection(tenant_id: str):
    cfg = get_tenant_config(tenant_id)
    return pymysql.connect(
        host=cfg.db_host,
        port=cfg.db_port,
        user=cfg.db_user,
        password=cfg.db_password,
        database=cfg.db_name,
        cursorclass=pymysql.cursors.DictCursor,
    )


def list_tables_impl(tenant_id: str) -> List[str]:
    conn = get_connection(tenant_id)
    try:
        with conn.cursor() as cur:
            cur.execute("SHOW TABLES")
            rows = cur.fetchall()
        if not rows:
            return []
        key = next(iter(rows[0].keys()))
        return [row[key] for row in rows]
    finally:
        conn.close()


def get_table_schema_impl(tenant_id: str, table_name: str) -> List[Dict[str, Any]]:
    conn = get_connection(tenant_id)
    try:
        with conn.cursor() as cur:
            cur.execute(f"DESCRIBE `{table_name}`")
            rows = cur.fetchall()
        return rows
    finally:
        conn.close()


def run_select_impl(
    tenant_id: str, sql: str, limit: int = 100
) -> List[Dict[str, Any]]:
    normalized = sql.strip().lower()
    if not normalized.startswith("select"):
        raise ValueError("Only SELECT queries are allowed in run_select")

    if "limit" not in normalized:
        sql = f"{sql.rstrip(';')} LIMIT {int(limit)}"

    conn = get_connection(tenant_id)
    try:
        with conn.cursor() as cur:
            cur.execute(sql)
            rows = cur.fetchall()
        return rows
    finally:
        conn.close()


def insert_row_impl(
    tenant_id: str, table_name: str, row: Dict[str, Any]
) -> Dict[str, Any]:
    if not row:
        raise ValueError("row object must not be empty")

    columns = ", ".join(f"`{col}`" for col in row.keys())
    placeholders = ", ".join(["%s"] * len(row))
    values = list(row.values())

    sql = f"INSERT INTO `{table_name}` ({columns}) VALUES ({placeholders})"

    conn = get_connection(tenant_id)
    try:
        with conn.cursor() as cur:
            cur.execute(sql, values)
            conn.commit()
            last_id = cur.lastrowid
        return {"insert_id": last_id}
    finally:
        conn.close()
