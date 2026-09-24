import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client=Groq(api_key=my_api_key)

model="openai/gpt-oss-20b"
role="user"

# three prompts
prompt1="HI"
prompt2="tell me about the time travel"
prompt3="write essay on cow in 1000 words"

prompts=[prompt1,prompt2,prompt3]

for prompt in prompts:
    # message me role and content
    message={
    "role": role,
    "content": prompt
    }
    messages=[message]
    response=client.chat.completions.create(model=model, messages=messages,max_tokens=50)
    usage = response.usage
    print(f"prompt:{prompt}-->your tokens:{usage.prompt_tokens} completion_tokens:{usage.completion_tokens} Finish Reason : {response.choices[0].finish_reason}")