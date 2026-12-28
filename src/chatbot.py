from langchain_ollama import ChatOllama

llm = ChatOllama(model="qwen3:1.7b", temperature=0.7, reasoning=False, num_predict=200)

def get_response(query: str) -> str:
    return llm.invoke(query).content
