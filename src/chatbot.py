from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2:latest", temperature=0.7, num_predict=200)

def get_response(query: str) -> str:
    return llm.invoke(query).content
