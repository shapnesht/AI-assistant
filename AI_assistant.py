from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="dummy_key"
)

response = client.chat.completions.create(
    model="qwen3:4b",
    messages=[
        {"role":"user", "content":"Hello LLM!! I'm Shapnesh."}
    ]
)

print(response.choices[0].message.content)