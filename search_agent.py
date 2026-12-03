import os
from dotenv import load_dotenv
from ddgs import DDGS
from agents import Agent, function_tool, ModelSettings

load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-6-luna")

INSTRUCTIONS = """
You are a research assistant.

Given a search term, use the web_search tool to search the web
and gather relevant information.

Produce a concise summary of the search results:
- Write 2-3 paragraphs.
- Keep the summary under 300 words.
- Capture the most important and relevant findings.
- Be factual and avoid making up information.
- Reply only with the summary.
"""


@function_tool
def web_search(query: str) -> str:
    """Search the web using DuckDuckGo and return relevant results."""

    try:
        results = DDGS().text(query, max_results=5)

        if not results:
            return "No search results were found."

        formatted_results = []

        for result in results:
            title = result.get("title", "No title")
            body = result.get("body", "No description")
            url = result.get("href", "No URL")

            formatted_results.append(
                f"Title: {title}\n"
                f"Description: {body}\n"
                f"URL: {url}"
            )

        return "\n\n".join(formatted_results)

    except Exception as e:
        return f"Search failed: {str(e)}"


settings = ModelSettings(tool_choice="required")

search_agent = Agent(
    name="Search Agent",
    instructions=INSTRUCTIONS,
    tools=[web_search],
    model=MODEL_NAME,
    model_settings=settings
)
