# AI Assistant

A minimal Python script that sends a message to a large language model running locally in [Ollama](https://ollama.com) and prints the reply.

It uses the official `openai` Python package, pointed at Ollama's OpenAI-compatible API, so no OpenAI account or real API key is needed.

## Requirements

- Python 3
- [Ollama](https://ollama.com/download), installed and running
- The `qwen3:4b` model

## Setup

1. Download the model:

   ```sh
   ollama pull qwen3:4b
   ```

2. Create and activate a virtual environment:

   ```sh
   python -m venv .venv
   ```

   | Shell | Activate command |
   | --- | --- |
   | PowerShell | `.venv\Scripts\Activate.ps1` |
   | Git Bash | `source .venv/Scripts/activate` |
   | macOS / Linux | `source .venv/bin/activate` |

3. Install the dependency:

   ```sh
   pip install openai
   ```

## Usage

```sh
python AI_assistant.py
```

The script sends one message, prints the model's response, and exits.

## Configuration

The settings are written directly in [AI_assistant.py](AI_assistant.py):

| Setting | Default | Description |
| --- | --- | --- |
| `base_url` | `http://localhost:11434/v1` | Address of the Ollama server |
| `api_key` | `dummy_key` | Placeholder. The client requires a value, and Ollama ignores it |
| `model` | `qwen3:4b` | Any model you have pulled into Ollama |
| `content` | A greeting | The message sent to the model |

## Troubleshooting

| Problem | Fix |
| --- | --- |
| Connection error | Check that Ollama is running. Start it with `ollama serve` |
| Model not found | Run `ollama pull qwen3:4b` |
| `No module named 'openai'` | Activate the virtual environment, then run `pip install openai` |
