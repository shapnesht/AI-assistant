from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, run_tool
from Utilities.utilities import Log
import os

load_dotenv()
# Maximum time a tool call can be chained.
MAX_STEPS = 3

client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)

messages = []

messages.append(
    {
        "role" : "system",
        "content" : "You should always answer within 20 words."
    }
)

while True:
    user_input = input("\n👦User: ")
    if user_input.lower() in ["exit", "bye", "quit"]:
        print("🤖Bye!!")
        break
    
    messages.append(
        {
            "role" : "user",
            "content":user_input
        }
    )
    
    for steps in range(MAX_STEPS):
        response = client.chat.completions.create(
            model=os.getenv("LLM_MODEL"),
            messages=messages,
            tools=TOOLS
        )
        
        msg = response.choices[0].message
        
        if not msg.tool_calls:
            break
        
        Log(f"Step {steps+1}: model requested {len(msg.tool_calls)} tool calls.")
        
        messages.append(msg)
        for tool_call in msg.tool_calls:            
            result = run_tool(tool_call)
            messages.append(
                {
                    "role" : "tool",
                    "tool_call_id" : tool_call.id,
                    "content" : str(result)
                }
            )
    else:
        fallback = "Sorry, We couldn't finish it within max step limit."
        messages.append(
            {
                "role" : "assistant",
                "content" : fallback
            }
        )
        print("🤖Assistant: " + fallback)
        continue
            
    response_message = msg.content or ""
    messages.append(
        {
            "role":"assistant", 
            "content":response_message
        }
    )
    
    print("🤖Assistant: " + response_message)