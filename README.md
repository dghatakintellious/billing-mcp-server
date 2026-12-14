# billing-mcp-server
For intelligent interaction with Billing Data

This is to build an MCP Server. The Server will have embedded tools to invoke Database calls or REST APIs. The MCP server can be discovered by different AI agents.

## Flow

```
LLM -> needs help from tool -> AI Agent Service/MCP Client -> MCP Server (e.g. /bcws/webresources/v1.0/mcp) -> BRM -> Agent -> LLM
```

## Project structure

```
billing-mcp-server/
├── pyproject.toml                 # package metadata and dependencies
├── .env.example                   # configuration template (copy to .env)
├── src/billing_mcp_server/
│   ├── __main__.py                # entry point: starts the server
│   ├── config.py                  # settings read from environment variables
│   ├── server.py                  # builds the MCP server and registers tools
│   ├── clients/
│   │   ├── db.py                  # read-only, named SQL queries (SQLAlchemy)
│   │   └── brm_rest.py            # async client for the BRM REST API (httpx)
│   └── tools/
│       ├── db_tools.py            # MCP tools backed by the database
│       └── brm_tools.py           # MCP tools backed by the BRM REST API
└── tests/
    └── test_server.py             # in-memory MCP client tests
```

## Tools

| Tool | Back-end | Purpose |
|------|----------|---------|
| `get_account_summary` | Database | Account name, status, currency |
| `get_recent_bills` | Database | Most recent bills for an account |
| `list_billing_queries` | Database | Names of the queries the server can run |
| `get_account_balance` | BRM REST | Current balances of an account |
| `get_bill_details` | BRM REST | Details of one bill |

Database tools only run the named, parameterised queries in `clients/db.py`; agents cannot send free-form SQL. The table names in those queries and the REST paths in `clients/brm_rest.py` are placeholders to adapt to your BRM installation.

## Getting started

Requires Python 3.11+.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"          # add ,oracle for the Oracle driver
cp .env.example .env              # then edit the values and export them
billing-mcp-server                # serves http://0.0.0.0:8000/bcws/webresources/v1.0/mcp
```

Set `MCP_TRANSPORT=stdio` to run it as a local process that an agent launches directly.

Run the tests:

```bash
pytest
```
