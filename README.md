# billing-mcp-server
For intelligent interaction with Billing Data

This is to build an MCP Server. The Server will have embedded tools to invoke Database calls or REST APIs. The MCP server can be discovered by different AI agents.

## Flow

```
LLM -> needs help from tool -> AI Agent Service/MCP Client -> MCP Server (e.g. /bcws/webresources/v1.0/mcp) -> BRM -> Agent -> LLM
```
