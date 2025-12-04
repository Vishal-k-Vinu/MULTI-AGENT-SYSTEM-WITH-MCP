import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from LLM import ask_llm

from MCP_Client.mcp_client import fs_client , search_client
import json 


def competitor_summary(query, competitors):
    prompt = f"""
    You are a research agent.
    The user wants to build: {query}

    Competitor data (raw): {competitors}

    Summarize:
    - strengths
    - weaknesses
    - gaps in market
    - opportunities
    """
    return ask_llm(prompt)

def research_agent(problem_stmt : str):
    competitors = search_client.call("search", {"query": problem_stmt})["result"]
    summary = competitor_summary(problem_stmt, competitors)
    report = {
        "query": problem_stmt,
        "competitors": competitors,
        "summary": summary
    }
    
    fs_client.call("write", {
    "path": "research/analysis.json",
    "content": json.dumps(report, indent=2)
    })
    return report

if __name__ == "__main__":
    idea = sys.argv[1] if len(sys.argv) > 1 else "default idea"
    research_agent(idea)
