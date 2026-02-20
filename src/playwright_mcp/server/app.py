"""FastMCP instance, lifespan, and tool registration. No business logic."""

from fastmcp import FastMCP

from playwright_mcp.browser import create_browser_lifespan
from playwright_mcp.server.dependencies import register_all_tools


def create_app() -> FastMCP:
    """Build the FastMCP app with browser lifespan and all tools registered."""
    mcp = FastMCP(
        name="Playwright MCP",
        instructions=(
            "Browser automation and web scraping. Use the tools to navigate, click, type, "
            "fill forms, take screenshots, and extract content from pages. For data extraction "
            "use browser_scrape with format 'text', 'html', or 'links'."
        ),
        lifespan=create_browser_lifespan,
    )
    register_all_tools(mcp)
    return mcp
