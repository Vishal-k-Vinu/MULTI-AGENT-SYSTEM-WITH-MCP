from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import pathlib
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

''' Ensure the base directory for storage exists '''
BASE_DIR = pathlib.Path("MCP_Storage")
BASE_DIR.mkdir(exist_ok=True)

class MCPRequest(BaseModel):
    op : str
    params : dict


def safe_path(p :str) -> pathlib.Path:
    ''' combine BASE_DIR and p, ensuring no path traversal occurs '''
    full = (BASE_DIR / p).resolve()
    try:
        ''' ensure full path is within BASE_DIR '''
        full.relative_to(BASE_DIR.resolve())
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid path")
    return full

@app.post("/")
async def root():
    return {"message": "MCP File Server is running."}


@app.post("/call")
async def call_FileServer(req : MCPRequest):
    op = req.op
    params = req.params

    if op == "read":
        ''' takes a "path" parameter and returns the file content '''
        path = safe_path(params["path"])
        if not path.exists():
            raise HTTPException(status_code=404, detail="File not found")
        return {"ok": True, "result": path.read_text(encoding="utf-8")}
    
    elif op == "write":
        path = safe_path(params["path"])
        '''it will create parent directories if they do not exist
        eg:If the folder path is:
           mcp_storage/files/logs/ and none of them exist, then:
           mcp_storage/ is created
           mcp_storage/files/ is created
           mcp_storage/files/logs/ is created'''
        path.parent.mkdir(parents=True, exist_ok=True)
        content = params["content"]
        path.write_text(content, encoding="utf-8")
        return {"ok": True, "result": "File written successfully"}
    
    elif op == "list":
        path = safe_path(params.get("path", "."))
        items = [
            {"name" : child.name , "is_dir" : child.is_dir()}
            for child in path.iterdir()
        ]
        return {"ok": True, "result": items}
    else:
        raise HTTPException(status_code=400, detail="Unsupported operation")