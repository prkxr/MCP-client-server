# MCP Chat

A CLI app with an MCP client and server for chatting with AI models — supports **cloud models via Anthropic API** or **local models via Ollama**.


---

## Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com) installed and running (for local models)
- An Anthropic API key (for cloud models)

---

## Installation

### Using `uv` (recommended)

```bash
# Clone the repo
git clone <your-repo-url>
cd mcp-chat

# Create virtual environment and install dependencies
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

### Using `pip`

```bash
# Clone the repo
git clone <your-repo-url>
cd mcp-chat

# Create virtual environment and install dependencies
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root:

```env
MODEL_PROVIDER=local  # "local" or "api"

# --- Anthropic API (if MODEL_PROVIDER=api) ---
ANTHROPIC_API_KEY=""

# --- Ollama Local (if MODEL_PROVIDER=local) ---
OLLAMA_MODEL=llama3
OLLAMA_BASE_URL=http://localhost:11434
```

---

## Notes

- The MCP server and client communicate over stdio by default.
- For local inference, model quality and speed depend on your hardware. A minimum of 8GB RAM is recommended; 16GB for larger models.
- Tool-calling support varies by Ollama model — `qwen2.5`, `mistral-nemo`, and `llama3.1` are reliable choices.