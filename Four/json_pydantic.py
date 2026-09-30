import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

from pydantic import BaseModel

class Ticket(BaseModel):
    name:str
    email:str
    issue:str

schema= Ticket.model_json_schema

response_format={
    "type":"json_object"
}

system_prompt= f""" extract the information and give according to this schema and give in json output {schema}"""

message_user={
    "role":"user",
    "content":system_prompt
}

load_dotenv()
my_api_key=os.getenv("GROQ_API")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client=Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role="user"
text="Hello my name is om.I have asus laptop which is not working at all.My address is Bhagalpur.My email is abc@gmail.com"
prompt=f"""
This is the customer ticket please provide the please extraxt the name,email and issue from this{text}
"""
# message me role and content
message={
    "role": role,
    "content": prompt
}

messages=[message_user,message]

response=client.chat.completions.create(model=model, messages=messages,response_format=response_format)
answer=response.choices[0].message.content
print(answer)


#how to print json

import json
raw_json= answer
data_file= json.loads(raw_json)
ticket=Ticket(**data_file)

print(ticket.name)
print(ticket.email)
