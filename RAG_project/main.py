from langchain_openai import ChatOpenAI
from langchain_community.document_loaders import TextLoader

model = ChatOpenAI(
    api_key='lm_studio',
    model= 'qwen/qwen3.5-9b',
    base_url="http://127.0.0.1:1234/v1"
)

data = TextLoader("RAG_project\\notes.txt")

docs = data.load()

response = model.invoke("Hi")
print(docs[0])