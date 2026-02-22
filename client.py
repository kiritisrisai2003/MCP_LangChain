from langchain_mcp_adapters import MultiServiceMCPClient
from langchain.prebuilt import create_react_agent
from langchain.groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
    client=MultiServiceMCPClient(
        {
            "math":{
                "command": "python",
                "args":["mathserver.py"],
                "transport":"studio",            }
        },
        {
            "weather":{
                "url":"http://localhost:8000/mcp",
                "transport":"streamable-http",

            }
        }
    )

    agent=create_react_agent(
        client,
        ChatGroq(model_name="llama3-8b-8192"),
        
    )


import os
os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")
tools=await client.get_tools()
model=ChatGroq(model="qwen-qwq-32b")
agent=create_react_agent(
    model,tools
)

math_response= await agent.ainvoke(
    {"messages": [{"role":"user","content":"what is ((3-2)+5)"}]}

)
print("Math response",math_response[messages][-1].content)

asyncio.run(main())







