from openai import OpenAI
import time

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="your_api_key_here"
)

# Try models in order
models = [
    "openrouter/auto",              # auto-picks best available free model
    "qwen/qwen3-coder:free",        # best free coding model right now
    "meta-llama/llama-4-scout:free",
    "meta-llama/llama-3.3-70b-instruct:free",
]

for model in models:
    try:
        print(f"Trying {model}...")
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "Say hello"}]
        )
        print(f"✅ Success with {model}")
        print(response.choices[0].message.content)
        break
    except Exception as e:
        print(f"❌ Failed: {e}\n")
        time.sleep(5)