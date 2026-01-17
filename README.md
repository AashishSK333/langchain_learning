# LangChain Learning

A repository for learning and experimenting with LangChain, LangGraph, and related AI/LLM tools.

## Project Structure

- `LangChain_Course_1/` - First course materials and exercises
- `LangChain_Course_2/` - Second course materials and exercises

## Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) - Fast Python package manager

## Setup

### 1. Install uv

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or with Homebrew
brew install uv
```

### 2. Environment Setup

Each course directory has its own virtual environment. Navigate to the course you want to work with:

```bash
cd LangChain_Course_1  # or LangChain_Course_2
```

Create and activate the virtual environment:

```bash
# Create venv and install dependencies
uv sync

# Activate the virtual environment
source .venv/bin/activate
```

### 3. Environment Variables

Create a `.env` file at the workspace root with your API keys:

```bash
# .env
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
LANGCHAIN_API_KEY=your_langchain_api_key
LANGCHAIN_TRACING_V2=true
```

## Running

After activating your virtual environment:

```bash
python main.py
```
