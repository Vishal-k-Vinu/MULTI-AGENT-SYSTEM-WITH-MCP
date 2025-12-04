import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from MCP_Client.mcp_client import MCPClient
import json
from LLM import ask_llm

client = MCPClient("http://127.0.0.1:5001/call")

def create_plan(ideas : str):
    prompt = f"""
    You are a planning agent.
    Generate 5 clear steps to build the following product:
    "{ideas}"
    some madatory steps to include are:
            "Research competitors",
            "Define user personas",
            "Write PRD skeleton",
            "Create API design",
            "Validate with QA agent"

    Respond in a Python list of strings.
    Return ONLY a valid JSON array of strings.
    Example:
    ["step 1", "step 2", "step 3"]

    NO explanation, NO numbering, ONLY JSON.
    """
    steps_response = ask_llm(prompt)
    steps = json.loads(steps_response)
    plan = {
        "ideas" : ideas,
        "steps" : steps,
        "outputs": ["PRD.md", "api_design.json"]
    }
    return plan

if __name__ == "__main__":
    idea = sys.argv[1] if len(sys.argv) > 1 else "default idea"
    plan = create_plan(idea)
    client.call("write", {
        "path": "plans/plan1.json",
        "content": json.dumps(plan, indent=2)
    })
