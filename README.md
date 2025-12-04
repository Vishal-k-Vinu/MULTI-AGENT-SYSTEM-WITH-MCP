*** Multi-Agent PRD Generator (MCP + Groq + FastAPI) ***

A fully automated Product Requirements Document (PRD) Generator powered by a multi-agent architecture, Groq LLM, and the Model Context Protocol (MCP).

This system takes a single user idea (e.g., “flight booking app”) and automatically generates:

 -> Development plan

 -> Competitor analysis 

 -> Professional PRD.md

 -> QA-reviewed PRD_final.md

All through a chain of autonomous agents.

 *** Features ***

 *** Planner Agent ***
Breaks the user idea into clear development steps.

*** Research Agent (MCP Search + LLM) ***
Performs real competitor and market research through:

*** MCP Search Server ***

*** LLM summarization ***

*** Writer Agent ***
Generates a complete, professional PRD.md using planner + research data.

*** QA Agent ***
Reviews the PRD, detects issues, and produces a polished PRD_final.md.

*** Orchestrator ***
Manages and executes all agents in sequence.

*** MCP Servers ***
search_server.py → Search competitor apps

fs_server.py → File storage for plans, research & PRDs

*** Architecture Diagram ***

User Idea
   │
   ▼
Planner Agent
   │
   ▼
Research Agent  (MCP Search + LLM)
   │
   ▼
Writer Agent  → PRD.md
   │
   ▼
QA Agent → PRD_final.md

 *** Technologies Used ***

Python
FastAPI
Groq API
MCP Protocol
Autonomous Agents
Markdown Document Generation
REST APIs

 *** Status ***

This project is fully functional and production-ready.
Future enhancements will include UI, PDF export, and multi-template PRDs.