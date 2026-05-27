import ollama

class OllamaService:
    def __init__(self, model: str):
        self.model = model

    def add_user_message(self, messages: list, message):
        messages.append({
            "role": "user",
            "content": str(message)
        })

    def add_assistant_message(self, messages: list, message: dict):
        # Ollama's chat response includes the full message dict in 'message'
        messages.append(message['message'])

    def text_from_message(self, message: dict) -> str:
        return message.get('message', {}).get('content', '') or ""

    def chat(
        self,
        messages,
        system=None,
        temperature=0.7,
        tools=None,
    ) -> dict:
        options = {"temperature": temperature}

        formatted_messages = messages.copy()
        if system:
            formatted_messages.insert(0, {"role": "system", "content": system})

        # Convert MCP/Anthropic tool schemas to Ollama (OpenAI style) format
        ollama_tools = []
        if tools:
            for tool in tools:
                ollama_tools.append({
                    "type": "function",
                    "function": {
                        "name": tool["name"],
                        "description": tool["description"],
                        # MCP commonly uses 'inputSchema'
                        "parameters": tool.get("input_schema") or tool.get("inputSchema", {})
                    }
                })

        response = ollama.chat(
            model=self.model,
            messages=formatted_messages,
            options=options,
            tools=ollama_tools if ollama_tools else None
        )

        return response