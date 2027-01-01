import json

from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP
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
    user_input = input("\nUser: ")
    if user_input.lower() in ["exit", "bye", "quit"]:
        print("Bye!!")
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
        
        messages.append(msg)
        for tool_call in msg.tool_calls:
            function_name = tool_call.function.name
            function_args = {}
            
            try:
                function_args = json.loads(tool_call.function.arguments or "{}")
                fn = FUNCTION_NAME_TO_FUNCTION_MAP[function_name]
                result = fn(**function_args)
            except Exception as e:
                result = f"Error while running {function_name}: {e}"
            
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
            print("Assistant: " + fallback)
            continue
    
    response_message = msg.content
    messages.append(
        {
            "role":"assistant", 
            "content":response_message
        }
    )
    
    print("Assistant: " + response_message)