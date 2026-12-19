import os
from dashscope import Generation
import dotenv
dotenv.load_dotenv()
response = Generation.call(
    model = "qwen-plus",
    prompt = "你好",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
)
print(response)