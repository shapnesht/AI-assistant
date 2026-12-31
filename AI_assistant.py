from openai import OpenAI
from dotenv import load_dotenv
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
        "content" : "You should always answer within 20 words and cross question whenever possible."
    }
)

while True:
    user_input = input("\nUser: ")
    if user_input.lower() in ["exit", "bye", "quit"]:
        print("Bye!!")
        break
    messages.append({"role":"user", "content":user_input})
    response = client.chat.completions.create(
        model=os.getenv("LLM_MODEL"),
        messages=messages
    )
    response_message = response.choices[0].message.content
    messages.append({"role":"assistant", "content":response_message})
    print("Assistant: " + response_message)