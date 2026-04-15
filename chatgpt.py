import os
import openai
import tiktoken
from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv()) # read local .env file

openai.api_key  = os.environ['OPENAI_API_KEY']

client = openai.OpenAI()
def get_completion(prompt, model="gpt-3.5-turbo"):
    messages = [{"role": "user", "content": prompt}]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0
    )
    return response.choices[0].message.content

def get_completion_from_messages(messages, temperature=1, model="gpt-3.5-turbo-0125"):
    resp = client.chat.completions.create(
        model=model,
        messages=messages,            # [{"role": "user", "content": "Ciao"}]
        temperature=temperature,
    )
    return resp.choices[0].message.content

def get_completion_and_token_count(messages, temperature=1, model="gpt-3.5-turbo-0125"):
    resp = client.chat.completions.create(
        model=model,
        messages=messages,          # es: [{"role":"user","content":"Ciao"}]
        temperature=temperature,
    )
    # Contenuto: con SDK >=1.x è un oggetto, non un dict
    msg = resp.choices[0].message
    content = msg.content if hasattr(msg, "content") else msg["content"]  # fallback compat

    # Token usage (se disponibile)
    usage = getattr(resp, "usage", None)
    token_dict = {}
    if usage is not None:
        token_dict = {
            "prompt_tokens": usage.prompt_tokens,
            "completion_tokens": usage.completion_tokens,
            "total_tokens": usage.total_tokens,
        }

    return content, token_dict

def get_completion_from_messages_category(messages, 
                                 model="gpt-3.5-turbo", 
                                 temperature=0, 
                                 max_tokens=500):
    resp = client.chat.completions.create(
        model=model,
        messages=messages,            # [{"role": "user", "content": "Ciao"}]
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return resp.choices[0].message.content







response = get_completion("What is the capital of France?")

print(response)



response = get_completion("Take the letters in lollipop \
and reverse them")
print(response)


response = get_completion("""Take the letters in \
l-o-l-l-i-p-o-p and reverse them""")
print(response)



messages =  [  
{'role':'system', 
 'content':"""You are an assistant who\
 responds in the style of Dr Seuss."""},    
{'role':'user', 
 'content':"""write me a very short poem\
 about a happy carrot"""},  
] 
response = get_completion_from_messages(messages, temperature=1)
print(response)




messages =  [  
{'role':'system',
 'content':'All your responses must be \
one sentence long.'},    
{'role':'user',
 'content':'write me a story about a happy carrot'},  
] 
response = get_completion_from_messages(messages, temperature =1)
print(response)


messages =  [  
{'role':'system',
 'content':"""You are an assistant who \
responds in the style of Dr Seuss. \
All your responses must be one sentence long."""},    
{'role':'user',
 'content':"""write me a story about a happy carrot"""},
] 
response = get_completion_from_messages(messages, 
                                        temperature =1)
print(response)





messages = [
{'role':'system', 
 'content':"""You are an assistant who responds\
 in the style of Dr Seuss."""},    
{'role':'user',
 'content':"""write me a very short poem \ 
 about a happy carrot"""},  
] 
response, token_dict = get_completion_and_token_count(messages)

print(response)

print(token_dict)





delimiter = "####"
system_message = f"""
You will be provided with customer service queries. \
The customer service query will be delimited with \
{delimiter} characters.
Classify each query into a primary category \
and a secondary category. 
Provide your output in json format with the \
keys: primary and secondary.

Primary categories: Billing, Technical Support, \
Account Management, or General Inquiry.

Billing secondary categories:
Unsubscribe or upgrade
Add a payment method
Explanation for charge
Dispute a charge

Technical Support secondary categories:
General troubleshooting
Device compatibility
Software updates

Account Management secondary categories:
Password reset
Update personal information
Close account
Account security

General Inquiry secondary categories:
Product information
Pricing
Feedback
Speak to a human

"""
user_message = f"""\
I want you to delete my profile and all of my user data"""
messages =  [  
{'role':'system', 
 'content': system_message},    
{'role':'user', 
 'content': f"{delimiter}{user_message}{delimiter}"},  
] 
response = get_completion_from_messages_category(messages)
print(response)




user_message = f"""\
Tell me more about your flat screen tvs"""
messages =  [  
{'role':'system', 
 'content': system_message},    
{'role':'user', 
 'content': f"{delimiter}{user_message}{delimiter}"},  
] 
response = get_completion_from_messages(messages)
print(response)

