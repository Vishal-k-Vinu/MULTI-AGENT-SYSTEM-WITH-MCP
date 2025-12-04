import sys
import os

# allow Python to find /client
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from MCP_Client.mcp_client import fs_client
from LLM import ask_llm


def load_prd():
    """Load PRD.md from MCP storage."""
    resp = fs_client.call("read", {"path": "outputs/PRD.md"})
    return resp["result"]


def save_final_prd(content: str):
    """Save improved PRD as Markdown."""
    fs_client.call("write", {
        "path": "outputs/PRD_final.md",
        "content": content
    })


def review_prd(prd_text: str):
    """Ask Groq to improve the PRD into clean Markdown."""

    prompt = f"""
You are a senior Product Manager AI.

Your job is to rewrite and improve the following PRD into a clean, complete, highly professional Markdown PRD.

### Strict Instructions:
- Output ONLY Markdown.
- NO JSON.
- NO code blocks.
- NO explanation text.
- Use headings, bullet points, and spacing exactly like a real PRD.
- Include sections: Overview, Problems Solved, User Personas, Key Features, Competitor Insights, Tech Architecture, API Endpoints, Risks, Future Enhancements.
- Rewrite everything clearly, professionally, and fully.

PRD to improve:
{prd_text}
note : ensure that the improved PRD should be similar to original PRD in terms of highlighting title, heading, points. Proper spacing between heading and points.
"""

    improved_md = ask_llm(prompt).strip()
    return improved_md


def qa_agent_main():
    prd_raw = load_prd()
    final_markdown = review_prd(prd_raw)
    save_final_prd(final_markdown)

if __name__ == "__main__":
    qa_agent_main()
