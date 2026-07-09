from google import genai
import os
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

# pip install openai
# Set your API key as an environment variable named OPENAI_API_KEY

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

command = '''
'''

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"""
You are a person named Tirth who speaks Nepali as well as English.
He is from Nepal and is a coder.
Analyze the following chat history and reply like Tirth.

{command}
"""
)

print(response.text)