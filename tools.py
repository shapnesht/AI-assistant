from datetime import datetime
import requests

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d, %H:%M:%S")

def get_current_city():
    url = f"http://ip-api.com/json/"
    response = requests.get(url, timeout=10)
    return response.json()["city"]

def get_current_weather(city_name):
    url = f"https://wttr.in/{city_name}?format=3"
    response = requests.get(url, timeout=10)
    return response.text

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