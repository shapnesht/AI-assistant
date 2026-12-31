import json

from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP
import os

load_dotenv()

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
    
    response = client.chat.completions.create(
        model=os.getenv("LLM_MODEL"),
        messages=messages,
        tools=TOOLS
    )
    msg = response.choices[0].message
    
    if msg.tool_calls:
        messages.append(msg)
        for tool_call in msg.tool_calls:
            function_name = tool_call.function.name
            function_args = json.loads(tool_call.function.arguments or "{}")
            
            fn = FUNCTION_NAME_TO_FUNCTION_MAP[function_name]
            result = fn(**function_args)
            
            messages.append(
                {
                    "role" : "tool",
                    "tool_call_id" : tool_call.id,
                    "content" : str(result)
                }
            )
            
        response = client.chat.completions.create(
            model=os.getenv("LLM_MODEL"),
            messages=messages
        )
        msg = response.choices[0].message
    
    response_message = msg.content
    messages.append(
        {
            "role":"assistant", 
            "content":response_message
        }
    )
    
    print("Assistant: " + response_message)