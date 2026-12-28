import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
import json
from prompts import system_prompt
from call_function import available_functions

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError("api key not found")

client = OpenAI(
    base_url = "https://openrouter.ai/api/v1",
    api_key = api_key
)

parser = argparse.ArgumentParser(description="chatbot")
parser.add_argument("user_prompt", type=str, help="user prompt")

parser.add_argument("--verbose", action="store_true", help="enable verbose output")

args = parser.parse_args()

messages = [
    {"role": "system", "content": system_prompt},
    {"role":"user", "content":args.user_prompt}
]

response = client.chat.completions.create(
            model = "openrouter/free",
            messages=messages,
            tools = available_functions
        )

if args.verbose:
    print("User prompt: ", messages[1]["content"])
    print("Prompt tokens: ", response.usage.prompt_tokens)
    print("Response tokens: ", response.usage.completion_tokens)

message = response.choices[0].message
if message.tool_calls:
    for tool_call in message.tool_calls:
        function_args = json.loads(tool_call.function.arguments or "{}")
        print(f"Calling function: {tool_call.function.name}({function_args})")
else:
    print(message.content)
