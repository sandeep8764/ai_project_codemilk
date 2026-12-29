from openai import OpenAI
from dotenv import load_dotenv
import os

# You MUST call load_dotenv() first so Python reads your .env file
load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEYS")
)

print("To Quit enter exit")
# Now we also track the conversation so i can pass this Conversation to the next message so LLm can remenber the previous messaage or Context beacuse the LLM is Stateless so everytime we pass all conversation why why context Window concepts comes in picture to remove or overcome form this various techniwies are developed like sliding Windows , summarization , RAG 
# so for this we send messages as LIST of THE Messages 
messages=[]
while True:
        user_input = input("\n Enter your Message:")
        if user_input.strip().lower() in ["exit", "good bye", "thank you", "quit"]:
                break
        messages.append(
                {
                        "role":"user",
                        "content":user_input
                        
                }
        )
        response = client.chat.completions.create(
            model=os.getenv("model"),
            # messages=[
            #         messages
            #     # {"role": "user", "content": user_input}
            # ]
            messages=messages
        )
        messages.append(
                        {
                                "role":"assistant",
                                "content":response.choices[0].message.content
                                
                        }
                )

        print(response.choices[0].message.content)
        # print(response.choices[0].message.role)
