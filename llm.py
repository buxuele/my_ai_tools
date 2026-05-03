

from openai import OpenAI # pip install openai

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key="sk-xxxxxxxxxxx21",
)


response = client.chat.completions.create(
  model="nvidia/nemotron-3-super-120b-a12b:free",
  messages=[
          {
            "role": "user",
            "content": "How many r's are in the word 'strawberry'?"
          }
        ],
  extra_body={"reasoning": {"enabled": True}}
)

# Extract the assistant message with reasoning_details
response = response.choices[0].message
print(response)

