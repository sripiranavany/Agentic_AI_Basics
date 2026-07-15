import os
from dotenv import load_dotenv
load_dotenv()
import google.generativeai as genai  # type: ignore

genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))
for model in genai.list_models():
    print(model.name)