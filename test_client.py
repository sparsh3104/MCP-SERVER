import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


API_KEY = "supersecretkey1"
TENANT_ID = "tenant1"


async def main() -> None:
    async with streamablehttp_client("http://127.0.0.1:8000/mcp") as (
        read_stream,
        write_stream,
        _,
    ):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            # 1) List tools
            tools = await session.list_tools()
            print("TOOLS:")
            for t in tools.tools:
                print(" -", t.name)

            # 2) list_tables
            print("\n== list_tables ==")
            res_tables = await session.call_tool(
                "list_tables",
                arguments={"api_key": API_KEY, "tenant_id": TENANT_ID},
            )
            print("list_tables raw:", res_tables)
            print("list_tables result:", res_tables.structuredContent)

            # 3) get_table_schema for 'users'
            print("\n== get_table_schema (users) ==")
            res_schema = await session.call_tool(
                "get_table_schema",
                arguments={
                    "api_key": API_KEY,
                    "tenant_id": TENANT_ID,
                    "table_name": "users",
                },
            )
            print("get_table_schema result:", res_schema.structuredContent)

            # 4) insert_row into users
            print("\n== insert_row (users) ==")
            res_insert = await session.call_tool(
                "insert_row",
                arguments={
                    "api_key": API_KEY,
                    "tenant_id": TENANT_ID,
                    "table_name": "users",
                    "row": {
                        "name": "Test User",
                        "email": "test@example.com",
                    },
                },
            )
            print("insert_row result:", res_insert.structuredContent)

            # 5) run_select from users
            print("\n== run_select (SELECT * FROM users) ==")
            res_select = await session.call_tool(
                "run_select",
                arguments={
                    "api_key": API_KEY,
                    "tenant_id": TENANT_ID,
                    "sql": "SELECT id, name, email FROM users ORDER BY id",
                    "limit": 10,
                },
            )
            print("run_select result:", res_select.structuredContent)


if __name__ == "__main__":
    asyncio.run(main())
