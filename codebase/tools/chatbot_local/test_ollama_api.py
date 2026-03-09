import requests
import json
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen3:1.7b"

prompt = "Explain what an LLM is in simple terms."

payload = {
    "model": MODEL,
    "prompt": prompt,
    "stream": False
}

print("🚀 Sending request to Ollama...")
start = time.time()

response = requests.post(OLLAMA_URL, json=payload, timeout=300)
response.raise_for_status()

data = response.json()
answer = data.get("response", "")

elapsed = time.time() - start

print("\n✅ Response received")
print("-" * 50)
print(answer)
print("-" * 50)
print(f"⏱️ Time taken: {elapsed:.2f} seconds")
