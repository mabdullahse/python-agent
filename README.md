# AI Research Agent (Python)

A production-style research assistant built with LangChain 1.x and Groq that can search the web, query Wikipedia, and return structured research results.

![AI Research Agent Flow](./agent-flow-diagram.svg)

## Why This Project

This project demonstrates how to build a practical tool-calling AI agent that can be shown to clients as a real workflow, not just a chat demo.

- Fast LLM inference through Groq
- Multi-tool orchestration with LangChain agents
- Structured output with Pydantic for reliable downstream use
- Optional result persistence to local report file
- Resilient handling for external API/tool failures

## Key Features

- Tool-calling agent architecture using `create_agent`
- Search integration with DuckDuckGo
- Knowledge lookup with Wikipedia
- Timestamped export to `research_output.txt`
- Schema-driven output:
	- `topic`
	- `summary`
	- `sources`
	- `tools_used`

## Architecture

The system follows this execution flow:

1. User enters a research question in CLI.
2. Agent receives the query with system instructions.
3. LLM (Groq model) decides whether to call tools.
4. Tools return evidence from web/Wikipedia or save output.
5. Agent composes final response.
6. Response is parsed into a strict Pydantic schema and printed.

## Project Structure

```text
.
├── main.py                  # Agent setup, prompting, invocation, parsing
├── tools.py                 # Search, wiki, and save tools
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables (API keys)
├── research_output.txt      # Saved research output (runtime generated)
└── agent-flow-diagram.svg   # End-to-end architecture diagram
```

## Tech Stack

- Python 3.14+
- LangChain 1.x
- LangChain Groq
- Pydantic
- DuckDuckGo Search
- Wikipedia API Wrapper

## Quick Start

### 1. Clone and Enter Project

```bash
git clone <your-repo-url>
cd agent-python
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create or update `.env`:

```env
GROQ_API_KEY="your_groq_api_key_here"
```

### 5. Run the Agent

```bash
./venv/bin/python main.py
```

## Example Usage

Prompt:

```text
What are the latest trends in reinforcement learning?
```

Typical output shape:

```text
topic='Reinforcement Learning'
summary='...'
sources=['...']
tools_used=['Wikipedia', 'search']
```

## Business Demo Value

This project is a strong showcase for client discussions around:

- AI-powered research automation
- Retrieval-augmented agent design
- Structured outputs for reporting pipelines
- Extensible tool ecosystems (easy to add domain tools)

## Next Enhancements

- Add PDF/Markdown report export
- Add source ranking and citation scoring
- Add Streamlit/React UI for non-technical users
- Add unit tests for tools and parser behavior
- Add observability and usage telemetry

## License

MIT.