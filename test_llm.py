from config import get_llm

llm, provider = get_llm()

response = llm.invoke("Say hello in one sentence.")

print(provider)
print(response.content)