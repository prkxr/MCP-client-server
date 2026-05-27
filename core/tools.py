import json
from typing import Optional, List, Dict, Any
from mcp.types import CallToolResult, Tool, TextContent
from mcp_client import MCPClient


class ToolManager:
    @classmethod
    async def get_all_tools(cls, clients: dict[str, MCPClient]) -> list[Tool]:
        tools = []
        for client in clients.values():
            tool_models = await client.list_tools()
            tools += [
                {
                    "name": t.name,
                    "description": t.description,
                    "input_schema": t.inputSchema,
                }
                for t in tool_models
            ]
        return tools

    @classmethod
    async def _find_client_with_tool(
        cls, clients: list[MCPClient], tool_name: str
    ) -> Optional[MCPClient]:
        for client in clients:
            tools = await client.list_tools()
            for t in tools:
                if t.name == tool_name:
                    return client
        return None

    @classmethod
    async def execute_tool_requests(
        cls, clients: dict[str, MCPClient], response: dict
    ) -> List[str]:
        tool_calls = response.get("message", {}).get("tool_calls", [])
        results = []

        for call in tool_calls:
            tool_name = call["function"]["name"]
            tool_input = call["function"].get("arguments", {})

            client = await cls._find_client_with_tool(
                list(clients.values()), tool_name
            )

            if not client:
                results.append(f"{tool_name}: not found")
                continue

            try:
                output = await client.call_tool(tool_name, tool_input)
                if output:
                    texts = [
                        item.text
                        for item in output.content
                        if isinstance(item, TextContent)
                    ]
                    results.append(f"{tool_name}: {json.dumps(texts)}")
                else:
                    results.append(f"{tool_name}: no output")

            except Exception as e:
                results.append(f"{tool_name}: error {str(e)}")

        return results