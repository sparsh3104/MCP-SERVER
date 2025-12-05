import argparse
from typing import Any, Dict, List

from mcp.server.fastmcp import FastMCP

from auth import require_api_key, AuthError
from db import (
    list_tables_impl,
    get_table_schema_impl,
    run_select_impl,
    insert_row_impl,
    TenantNotFoundError,
)
from config import HOST, PORT


mcp = FastMCP(
    name="mysql-mcp-server",
    stateless_http=True,
    json_response=True,
    host=HOST,
    port=PORT,
)


def _guard(api_key: str) -> None:
    """Central auth helper to keep tools clean."""
    require_api_key(api_key)


@mcp.tool()
def list_tables(api_key: str, tenant_id: str) -> List[str]:
    """
    List all tables in the tenant's MySQL database.
    """
    _guard(api_key)
    try:
        return list_tables_impl(tenant_id)
    except TenantNotFoundError as e:
        raise ValueError(str(e))


@mcp.tool()
def get_table_schema(
    api_key: str, tenant_id: str, table_name: str
) -> List[Dict[str, Any]]:
    """
    Get MySQL DESCRIBE output for a table in the given tenant's database.
    """
    _guard(api_key)
    try:
        return get_table_schema_impl(tenant_id, table_name)
    except TenantNotFoundError as e:
        raise ValueError(str(e))


@mcp.tool()
def run_select(
    api_key: str,
    tenant_id: str,
    sql: str,
    limit: int = 100,
) -> List[Dict[str, Any]]:
    """
    Execute a read-only SELECT query against the tenant's database.
    """
    _guard(api_key)
    try:
        return run_select_impl(tenant_id, sql, limit)
    except TenantNotFoundError as e:
        raise ValueError(str(e))


@mcp.tool()
def insert_row(
    api_key: str,
    tenant_id: str,
    table_name: str,
    row: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Insert a single row into the given table.
    """
    _guard(api_key)
    try:
        return insert_row_impl(tenant_id, table_name, row)
    except TenantNotFoundError as e:
        raise ValueError(str(e))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="MySQL MCP server (stdio / sse / streamable-http)"
    )
    parser.add_argument(
        "--transport",
        choices=["stdio", "sse", "http"],
        default="stdio",
        help="MCP transport: stdio (default), sse, or http (streamable-http)",
    )
    args = parser.parse_args()

    if args.transport == "stdio":
        mcp.run(transport="stdio")
    elif args.transport == "sse":
        mcp.run(transport="sse")
    elif args.transport == "http":
        mcp.run(transport="streamable-http")


if __name__ == "__main__":
    main()
