import os
from dotenv import load_dotenv
from google import genai
import sys
from google.genai import types
from functions.get_files_info import *
from functions.get_file_content import *
from functions.run_python_file import *
from functions.write_file import *
from functions.call_function import *

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print('wrong number of args')
        exit(1)
    isVerbose = False
    if len(sys.argv) == 2 or sys.argv[2] == "--verbose":
        prompt = sys.argv[1]
        if len(sys.argv) == 3:
            isVerbose = True
    else:
        prompt = sys.argv[2]
        if sys.argv[1] == "--verbose":
            isVerbose = True
    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]
    attempts = 0
    while attempts < 20:
        attempts += 1
        response = client.models.generate_content(model='gemini-2.0-flash-001', contents=messages, config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions]))
        for candidate in response.candidates:
            messages.append(candidate.content)
        if response.text != None:
            print(response.text)
        if response.function_calls == None:
            break
 
        for item in response.function_calls:
            res = call_function(item, isVerbose)
            if not res.parts[0].function_response.response:
                raise Exception('missing field')
            if isVerbose:
                print(f"-> {res.parts[0].function_response.response}")
            messages.append(
                types.Content(role="user", parts=res.parts)
            )
    prompt_tokens = response.usage_metadata.prompt_token_count
    response_tokens = response.usage_metadata.candidates_token_count
    if not isVerbose:
        return
    print('Prompt tokens:', prompt_tokens)
    print('Response tokens:', response_tokens)
    print(f"User prompt: {prompt}")

if __name__ == "__main__":
    main()
