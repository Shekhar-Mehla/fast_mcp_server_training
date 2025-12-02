from mcp.server.fastmcp.server import FastMCP


mcp = FastMCP(
    "Demo 🚀",
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

async def add_cors_headers(request, call_next):
    response = await call_next(request)
    response.headers["Access-Control-Allow-Origin"] = "http://localhost:5173"
    response.headers["Access-Control-Allow-Methods"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "*"
    return response

@mcp.tool()
def add(a:int,b:int)->int:
  """add two number"""
  result = a+b
  return result
if __name__ == "__main__":
    mcp.run()



