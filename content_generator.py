from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="YOUR_OPENROUTER_API_KEY"
)

topic = input("Enter a topic: ")

prompt = f"""
Generate the following for the topic: {topic}

1. A marketing blog (200-300 words)
2. An SEO-optimized description (50-100 words)
3. Three different social media post variants

Format the response clearly with headings.
"""

response = client.chat.completions.create(
    model="openrouter/auto",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print(response.choices[0].message.content)