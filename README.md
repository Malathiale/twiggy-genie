# Twiggy Genie
Commerce API, MCP server (`/mcp`) and chat agent in one Python service with no dependencies.

Run: `python main.py`. Test: `python test.py`. Eval: `python eval.py <url>`.
Env vars for chat: `LLM_URL` (OpenAI-compatible chat completions URL), `LLM_KEY`, `LLM_MODEL` (must support tool calling).

## Test token
`curl -X POST <url>/api/eval/token -d '{"diet":"veg","allergens":["peanut"],"city":"Pune","budget":500}'`
Use it as `Authorization: Bearer <token>` on `<url>/mcp`.

## Eval results
Not run yet.

## Limits
SQLite on a free host resets on redeploy or restart. Order status advances every 30 s. Cost per chat is not measured.

## Screenshots
Taken from a local run. Cart and order were filled through the API, not the AI chat.

![Sign up](screenshot_signup.png)
![Cart and order](screenshot_cart_order.png)
