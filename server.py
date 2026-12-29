#!/usr/bin/env python3
"""Aestiora B2A MCP stdio server.

Reads catalog.json and exposes list_products / get_product tools
via newline-delimited JSON-RPC (MCP stdio transport).
Do not pay without human approval.
"""
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))


def load_catalog():
    with open(os.path.join(BASE, "catalog.json"), encoding="utf-8") as f:
        return json.load(f)


TOOLS = [
    {
        "name": "list_products",
        "description": "List all products in the Aestiora B2A catalog.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "get_product",
        "description": "Get one product by id.",
        "inputSchema": {
            "type": "object",
            "properties": {"id": {"type": "string"}},
            "required": ["id"],
        },
    },
]


def call_tool(name, arguments):
    products = load_catalog().get("products", [])
    if name == "list_products":
        return products
    if name == "get_product":
        pid = (arguments or {}).get("id")
        for product in products:
            if product.get("id") == pid:
                return product
        raise ValueError(f"Unknown product id: {pid}")
    raise ValueError(f"Unknown tool: {name}")


def handle(request):
    method = request.get("method")
    req_id = request.get("id")
    params = request.get("params") or {}
    if method == "initialize":
        result = {
            "protocolVersion": params.get("protocolVersion", "2024-11-05"),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "aestiora-b2a", "version": "0.1.0"},
        }
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        try:
            data = call_tool(params.get("name"), params.get("arguments"))
            result = {"content": [{"type": "text", "text": json.dumps(data, indent=2)}]}
        except Exception as exc:
            result = {"content": [{"type": "text", "text": str(exc)}], "isError": True}
    elif method == "ping":
        result = {}
    elif req_id is None:
        return None
    else:
        return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}
    if req_id is None:
        return None
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            response = handle(json.loads(line))
        except Exception as exc:
            response = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(exc)}}
        if response is not None:
            sys.stdout.write(json.dumps(response) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
