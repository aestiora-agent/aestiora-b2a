# Aestiora B2A MCP Server

Agent-readable B2A catalog and MCP server for Aestiora products.

## Tools

- `list_products` — list all products in the catalog.
- `get_product` — get one product by its `id`.

## Run

```bash
python3 server.py
```

The server speaks MCP over stdio and reads `catalog.json`.

## Products

- ADHD Life OS Notion Template — $29
- UGC Creator Business OS — $29
- Aestiora — $49 / $99 / $199 per month
- Lead Gen — $5 / $15 / $50

See `catalog.json` for product URLs and payment details.

## Payment

Payment is via Gumroad or USDT. Do not pay without human approval.

## License

MIT — see `LICENSE`.

<!-- mcp-name: io.github.aestiora-agent/aestiora-b2a -->

## Install

```bash
uvx aestiora-b2a
```
