import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from metadata import UsageLog
from prompts import system_prompt
from functions.call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("Gemini API key not found.")

client = genai.Client(api_key=api_key)
ai_model = "gemini-2.5-flash"
usage = UsageLog()

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
is_verbose = args.verbose

def verbose(text:str):
    if not is_verbose:
        return
    print(text)

def prompt(content:str):
    verbose(f"User prompt: {content}")
    messages = [types.Content(role="user", parts=[types.Part(text=content)])]
    try:
        resp = client.models.generate_content(
            model=ai_model, 
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                tools=[available_functions],
                ),
            )
    except errors.APIError as e:
        print(e.code)
        print(e.message)
        return
    if resp.usage_metadata is None:
        raise RuntimeError("Failed API request.")
    
    # list calling functions
    if resp.function_calls:
        for function_call in resp.function_calls:
            func_result = call_function(function_call, is_verbose)
            if func_result.parts is None:
                raise Exception("Something went wrong during function call, result missing [parts]")
            if func_result.parts[0].function_response is None:
                raise Exception("Something went wrong during function call, result missing [function_response]")
            if func_result.parts[0].function_response.response is None:
                raise Exception("Something went wrong during function call, result missing [function_response.response]")
            
            verbose(f"-> {func_result.parts[0].function_response.response}")

    print(f"Gemini: {resp.text}")
    verbose(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}")
    verbose(f"Response tokens: {resp.usage_metadata.candidates_token_count}")
    usage.log( content, resp)

def main():
    # Now we can access `args.user_prompt`
    prompt(args.user_prompt)
    
    

if __name__ == "__main__":
    main()
