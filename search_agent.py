
from agents import Agent, function_tool, ModelSettings
from ddgs import DDGS
from dotenv import load_dotenv
import os

load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "qwen3:8b")


@function_tool
def web_search(query: str) -> str:
    """Search the web using DuckDuckGo and return relevant results."""

    results = DDGS().text(query, max_results=5)

    return "\n\n".join(
        f"Title: {r['title']}\n"
        f"URL: {r['href']}\n"
        f"Summary: {r['body']}"
        for r in results
    )


INSTRUCTIONS = """
You are a research assistant. Given a search term, you search the web
for that term and produce a concise summary of the results.

The summary must be 2-3 paragraphs and less than 300 words.
Capture the main points and be succinct.
Reply only with the summary.
"""

settings = ModelSettings(tool_choice="required")

tools = [web_search]

search_agent = Agent(
    name="Search Agent",
    instructions=INSTRUCTIONS,
    tools=tools,
    model=MODEL_NAME,
    model_settings=settings
)
