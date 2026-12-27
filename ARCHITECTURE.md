# Architecture
Browser → `/api/chat` (SSE) → agent loop → tools. MCP clients → `/mcp` → the same tools → SQLite.

- Rules live in code: diet, allergens, city, closed restaurants and budget are checked in the tool functions, so no prompt can bypass them.
- Confirmation id: single use, 5 minutes, tied to the exact cart. The agent has no `place_order` tool; code places the order only when the user replies yes.
- Ask or act: the system prompt asks one question only if no dish can be chosen.
- Injection: restaurant descriptions are never returned by any tool.
- ETA: prep time + 3 minutes per km. Default location is the centre of the city's restaurants.
- MCP: stateless Streamable HTTP with JSON responses.
