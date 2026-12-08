# Deep Research Agent

A multi-agent research pipeline built with the OpenAI Agents SDK. Give it a question and it plans searches, runs them, writes a report, and emails it.

## Agents

- **Planner**: turns the question into search queries
- **Search**: runs each query with DuckDuckGo (`ddgs`) and summarises results (local Ollama `qwen3:8b`)
- **Writer**: writes a markdown report
- **Email**: sends the report as an HTML email

## Tech

- OpenAI Agents SDK
- Ollama (`qwen3:8b`)
- ddgs (DuckDuckGo search)
- Pydantic
- Jupyter Notebook
