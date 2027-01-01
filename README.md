# AI Assistant

A command-line chat assistant written in Python. By default it talks to a large language model running locally in [Ollama](https://ollama.com).

It uses the official `openai` Python package, pointed at Ollama's OpenAI-compatible API, so the default setup needs no OpenAI account or real API key.

## Features

- Interactive chat in the terminal
- Conversation history, kept until you exit
- Short answers: the system prompt asks for 20 words or fewer
- Tool calling: the model can get the current time, your city and the weather
- Tool chaining: the model can use one tool's result to call another
- Optional debug log of every tool call
- Server, key and model set through environment variables

## How it works

```mermaid
flowchart TD
    Start([Start]) --> Init[Load .env, create the client,<br>add the system prompt]
    Init --> Input[/Read user input/]
    Input --> Exit{exit, bye or quit?}
    Exit -- Yes --> Bye([Print Bye and stop])
    Exit -- No --> AddUser[Add the message to history]
    AddUser --> Ask[Send history and tools to the model]
    Ask --> Tool{Tool calls in the reply?}
    Tool -- No --> Save[Add the reply to history]
    Tool -- Yes --> Run[Add the request to history,<br>run each tool and add its result]
    Run --> Limit{3 requests made<br>for this message?}
    Limit -- No --> Ask
    Limit -- Yes --> Fallback[Use the fallback message]
    Fallback --> Save
    Save --> Print[/Print the reply/]
    Print --> Input
```

Each message allows up to 3 requests to the model, set by `MAX_STEPS`. If the third reply still asks for tools, the assistant says it couldn't finish.

For example, "What's the weather where I am?" takes three requests: find the city, get its weather, then answer.

## Tools

| Tool | What it does | External service |
| --- | --- | --- |
| `get_current_time` | Returns the local date and time | None |
| `get_current_city` | Estimates your city from your IP address | [ip-api.com](http://ip-api.com), over plain HTTP |
| `get_current_weather` | Returns the weather for a city | [wttr.in](https://wttr.in) |

The city and weather tools need an internet connection. The model can run locally, but these tools send your IP address or the city name to the services above.

If a tool fails, the error is returned to the model as the tool's result.

## Requirements

- Python 3
- [Ollama](https://ollama.com/download), installed and running
- A model that supports tool calling, such as `qwen3:4b`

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

3. Install the dependencies:

   ```sh
   pip install openai python-dotenv requests
   ```

4. Create your `.env` file from the example:

   ```sh
   cp .env.example .env
   ```

## Usage

```sh
python AI_assistant.py
```

Type a message at the `User:` prompt. To leave, type `exit`, `bye` or `quit`.

## Configuration

Set these in `.env`, which Git ignores:

| Variable | Example | Description |
| --- | --- | --- |
| `BASE_URL` | `http://localhost:11434/v1` | Address of the model server |
| `API_KEY` | `dummy_key` | The client requires a value. Ollama ignores it |
| `LLM_MODEL` | `qwen3:4b` | Name of the model to use |
| `DEBUG` | `True` | Shows tool calls and results. Only the exact value `True` turns it on |

The system prompt is set in [AI_assistant.py](AI_assistant.py).

## Project structure

| File | Purpose |
| --- | --- |
| [AI_assistant.py](AI_assistant.py) | Chat loop and tool call handling |
| [tools.py](tools.py) | Tool functions, their descriptions and `run_tool` |
| [Utilities/utilities.py](Utilities/utilities.py) | Debug logging |
| [.env.example](.env.example) | Template for `.env` |

## Adding a tool

In [tools.py](tools.py):

1. Write the function.
2. Add its description and parameters to `TOOLS`.
3. Add its name to `FUNCTION_NAME_TO_FUNCTION_MAP`.

The result is converted to text before it goes back to the model.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| Connection error | Check that Ollama is running. Start it with `ollama serve` |
| Model not found | Run `ollama pull` with the name in `LLM_MODEL` |
| `No module named 'openai'`, `'dotenv'` or `'requests'` | Activate the virtual environment, then install the dependencies |
| Error about a missing API key or model | Check that `.env` exists and sets `BASE_URL`, `API_KEY` and `LLM_MODEL` |
| City or weather doesn't work | Check your internet connection, and set `DEBUG=True` to see the error |
