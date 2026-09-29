import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client=Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role="user"
text="Hello my name is om.I have asus laptop which is not working at all.My address is Bhagalpur.My email is abc@gmail.com"
prompt=f"""
This is the customer ticket please provide the please extraxt the name and address from this{text}
"""
# message me role and content
message={
    "role": role,
    "content": prompt
}

messages=[message]

response=client.chat.completions.create(model=model, messages=messages, temperature=2)
answer=response.choices[0].message.content
print(answer)