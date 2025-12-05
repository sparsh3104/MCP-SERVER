\# MySQL MCP Server (Stateless, Multi-Tenant)



This is a \*\*stateless Model Context Protocol (MCP) server\*\* that exposes MySQL database tools over STDIO / SSE / HTTP using the official Python MCP SDK (`FastMCP`).



The server is \*\*multi-tenant aware\*\* and uses `tenant\_id` to select the database for each request. All tools are \*\*stateless\*\*: they receive all context (API key, tenant id, arguments) on every call, and the server does not store per-session state.



---



\## Features



\- ✅ Platform: \*\*MySQL\*\*

\- ✅ Tech stack: \*\*Python + MCP FastMCP\*\*

\- ✅ 4 functional tools:

&nbsp; - `list\_tables`

&nbsp; - `get\_table\_schema`

&nbsp; - `run\_select`

&nbsp; - `insert\_row`

\- ✅ Stateless by design (`stateless\_http=True`, no in-memory sessions)

\- ✅ Multi-tenant support via `tenant\_id`

\- ✅ API key authentication on all tools

\- ✅ Transport selectable via CLI:

&nbsp; - `stdio`

&nbsp; - `sse`

&nbsp; - `streamable-http` (HTTP)



---



\## Project Structure



```text

D:\\MCP SERVER\\

&nbsp; ├─ server.py       # Main MCP server entrypoint

&nbsp; ├─ db.py           # MySQL helpers and tool implementations

&nbsp; ├─ auth.py         # API key auth logic

&nbsp; ├─ config.py       # Env loading, tenant configuration

&nbsp; ├─ test\_client.py  # Small script to test MCP HTTP endpoint

&nbsp; ├─ .env            # Local environment configuration (not committed)

&nbsp; ├─ .env.example    # Example env file for others

&nbsp; ├─ requirements.txt

&nbsp; └─ README.md



