import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from MCP_Client.mcp_client import fs_client , search_client
import json
import subprocess

def run_planner_agent(idea : str):
    print("Running planner agent...")
    subprocess.run(["python", "Agents/planner_agent.py", idea], check=True)
    plan = json.loads(fs_client.call("read",{"path":"plans/plan1.json"})["result"])
    return plan

def run_research_agent(idea : str):
    print("Running research agent...")
    subprocess.run(["python", "Agents/research_agent.py", idea], check=True)
    research = json.loads(fs_client.call("read",{"path":"research/analysis.json"})["result"])
    return research

def run_writer_agent():
    print("Running writer agent...")
    subprocess.run(["python", "Agents/writer_agent.py"], check=True)    
    print("PRD.md file generated inside outputs/.")

def run_qa_agent():
    print("Running QA agent...")
    subprocess.run(["python", "Agents/QA_agent.py"], check=True)    
    print("PRD_final.md file generated inside outputs/.")


def orchestrator_agent_main(idea : str):
    print("Starting Multi-Agent workflow ")
    print(f"User Idea:{idea}")
    plan = run_planner_agent(idea)
    research = run_research_agent(idea)
    run_writer_agent()
    run_qa_agent()
    print("Workflow completed.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python orchestrator_agent.py \"your idea here\"")
        sys.exit(1)

    user_idea = sys.argv[1]
    orchestrator_agent_main(user_idea)