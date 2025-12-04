import requests

class MCPClient:
 
    ''' To set the URL for the MCP server'''
    def __init__(self,url):
        self.url = url
    
    ''' To call the MCP server with operation and parameters'''
    def call(self, op: str, params: dict):
        payload = {
            "op" : op,
            "params" : params
        }
        r = requests.post(self.url, json=payload, timeout=10)
        r.raise_for_status()
        return r.json()

fs_client = MCPClient("http://127.0.0.1:5001/call")
search_client = MCPClient("http://127.0.0.1:5002/call")

    