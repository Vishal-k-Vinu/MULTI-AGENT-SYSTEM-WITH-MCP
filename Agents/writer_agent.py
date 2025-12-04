import sys
import os
import json

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from MCP_Client.mcp_client import fs_client
from LLM import ask_llm


def load_json(path):
    """Load JSON file safely from MCP filesystem."""
    resp = fs_client.call("read", {"path": path})
    return json.loads(resp["result"])


def save_prd(md_text: str):
    """Save PRD.md"""
    fs_client.call("write", {
        "path": "outputs/PRD.md",
        "content": md_text
    })


def writer_agent_main():
    # Load planner + research output
    plan = load_json("plans/plan1.json")
    research = load_json("research/analysis.json")

    idea = plan.get("ideas", "Unnamed Product")
    steps = plan.get("steps", [])

    competitors = research.get("competitors", [])
    insights = research.get("market_insights", [])

    # Convert lists to markdown text
    formatted_steps = "\n".join([f"- {s}" for s in steps])

    formatted_competitors = "\n".join([
        f"### {c.get('name','Unknown')}\n"
        f"- **Description**: {c.get('description','')}\n"
        f"- **Key Features**: {', '.join(c.get('key_features', []))}\n"
        f"- **Strengths**: {', '.join(c.get('strengths', []))}\n"
        f"- **Weaknesses**: {', '.join(c.get('weaknesses', []))}\n"
        for c in competitors
    ])

    formatted_insights = "\n".join([f"- {i}" for i in insights])

    # Final PRD generation prompt
    prompt = f"""
You are a senior product manager.

Write a complete, polished PRD in **Markdown format** for:

# {idea}

Use these inputs:

### Steps From Planner:
{formatted_steps}

### Competitor Research:
{formatted_competitors}

### Market Insights:
{formatted_insights}

### STRICT RULES:
- Output ONLY Markdown.
- No JSON.
- No explanations.
- No code blocks.
- Use clean professional English.
- Include ALL sections:
    - Title
    - Overview
    - Problems Solved
    - User Personas
    - Key Features
    - Competitor Insights
    - Tech Architecture (High-Level)
    - API Endpoints
    - Risks
    - Future Enhancements
- The PRD must be structured, readable, professional.

Start writing the PRD now.
"""

    prd_text = ask_llm(prompt).strip()

    save_prd(prd_text)

    print("✅ Writer Agent Completed. PRD.md generated.")


if __name__ == "__main__":
    writer_agent_main()
