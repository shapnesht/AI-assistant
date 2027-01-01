from datetime import datetime
import requests
from Utilities.utilities import Log
import json

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d, %H:%M:%S")

def get_current_city():
    url = f"http://ip-api.com/json/"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()["city"]

def get_current_weather(city_name):
    url = f"https://wttr.in/{city_name}?format=3"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text

def run_tool(tool_call):
    function_name = tool_call.function.name
    function_args = {}
    try:
        function_args = json.loads(tool_call.function.arguments or "{}")
        fn = FUNCTION_NAME_TO_FUNCTION_MAP[function_name]
        Log(f"🔧 {function_name}({function_args})")
        result = fn(**function_args)
    except Exception as e:
        result = f"Error while running {function_name}: {e}"
    
    Log(f"   ⏭️  {result}")
    return result

TOOLS = [
    {
        "type" : "function",
        "function" : {
            "name" : "get_current_time",
            "description" : "Get current date and time as a formatted string.",
            "parameters" : {
                "type" : "object",
                "properties" : {}
            }
        }
    },
    {
        "type" : "function",
        "function" : {
            "name" : "get_current_city",
            "description" : "Gets the current city of the user. Use this whenever user says to use (current location, my location, my hometown).",
            "parameters" : {
                "type" : "object",
                "properties" : {}
            }
        }
    },
    {
        "type" : "function",
        "function" : {
            "name" : "get_current_weather",
            "description" : "Get the current weather of the city.",
            "parameters" : {
                "type" : "object",
                "properties" : {
                    "city_name" : {
                        "type" : "string",
                        "description" : "This is the city name for which we want to find the current weather."
                    }
                },
                "required" : ["city_name"]
            }
        }
    }
]

FUNCTION_NAME_TO_FUNCTION_MAP = {
    "get_current_time" : get_current_time,
    "get_current_city" : get_current_city,
    "get_current_weather" : get_current_weather,
}