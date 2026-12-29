from openai import OpenAI
from dotenv import load_dotenv
import os

# You MUST call load_dotenv() first so Python reads your .env file
load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEYS")
)

while True:
        user_input = input("\n Enter your Message:")
        if user_input.strip().lower() in ["exit", "good bye", "thank you", "quit"]:
                break
        response = client.chat.completions.create(
            model=os.getenv("model"),
            messages=[
                {"role": "user", "content": user_input}
            ]
        )

        print("Assistant->de" +response.choices[0].message.content)
