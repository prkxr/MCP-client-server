from core.ollama_service import OllamaService
from mcp_client import MCPClient
from core.tools import ToolManager

class Chat:
    def __init__(self, llm_service: OllamaService, clients: dict[str, MCPClient]):
        self.llm_service: OllamaService = llm_service
        self.clients: dict[str, MCPClient] = clients
        self.messages: list[dict] = []

    async def _process_query(self, query: str):
        self.messages.append({"role": "user", "content": query})

    async def run(
        self,
        query: str,
    ) -> str:
        final_text_response = ""
        await self._process_query(query)

        while True:
            response = self.llm_service.chat(
                messages=self.messages,
                tools=await ToolManager.get_all_tools(self.clients),
            )

            self.llm_service.add_assistant_message(self.messages, response)
            
            # Check if Ollama decided to call a tool
            message_data = response.get("message", {})
            tool_calls = message_data.get("tool_calls")

            if tool_calls:
                text_content = self.llm_service.text_from_message(response)
                if text_content:
                    print(text_content)
                
                # Execute tools 
                # Note: Depending on your ToolManager implementation, you might need to adapt it 
                # to extract the tool name/args from Ollama's `tool_calls` format.
                tool_result_parts = await ToolManager.execute_tool_requests(
                    self.clients, response 
                )

                # Feed the tool results back to the LLM as a user message
                self.llm_service.add_user_message(
                    self.messages, 
                    f"Tool execution results:\n{tool_result_parts}"
                )
            else:
                final_text_response = self.llm_service.text_from_message(
                    response
                )
                break

        return final_text_response