from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from LLM import ask_llm
import json


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)
class MCPRequest(BaseModel):
    op : str
    params : dict   


def research_competitors(query):
    prompt = f"""You MUST return output EXACTLY as valid JSON with NO markdown or extra text:

{{
    "{query}": [
        {{
            "name": "COMPETITOR_1",
            "features": [
                "feature1",
                "feature2",
                "feature3"
            ]
        }},
        {{
            "name": "COMPETITOR_2",
            "features": [
                "feature1",
                "feature2",
                "feature3"
            ]
        }}
    ]
}}

Rules:
- Replace COMPETITOR_1 and COMPETITOR_2 with minimum 5 real competitors for: {query} 
- Replace features with real, specific features
- Return ONLY valid JSON, nothing else
- Do NOT add markdown code blocks
- Do NOT add explanations
"""
    
    res = ask_llm(prompt)
    return res


@app.post("/")
async def root():
    return {"message": "MCP Search Server is running."}


@app.post("/call")
async def call_SearchServer(req : MCPRequest):
    op = req.op
    params = req.params
    if op == "search":
        query = params["query"].lower()
        try:
            response_text = research_competitors(query)
            # Parse the LLM response as JSON
            response_dict = json.loads(response_text)
            results = response_dict.get(query, [])
        except (json.JSONDecodeError, KeyError) as e:
            raise HTTPException(status_code=500, detail=f"Error parsing LLM response: {str(e)}")
        return {"ok": True, "result": results}
    else:
        raise HTTPException(status_code=400, detail="Unsupported operation")








