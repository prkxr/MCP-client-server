# MCP Chat

CLI app for chatting with AI models using **API (Anthropic)** or **local models (Ollama)**.

## Setup

### 1. Environment

Create `.env`:

```env
MODEL_PROVIDER=local  # "local" or "api"

# API (if using api)
ANTHROPIC_API_KEY=""

# Local (if using local)
OLLAMA_MODEL=llama3
OLLAMA_BASE_URL=http://localhost:11434