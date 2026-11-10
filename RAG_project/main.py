from langchain_openai import ChatOpenAI

model = ChatOpenAI(
    api_key='lm_studio',
    model= 'qwen/qwen3.5-9b',
    base_url="http://127.0.0.1:1234/v1"
)

