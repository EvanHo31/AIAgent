import os
import argparse
from config import MAX_LOOP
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

def generate(messages:list[types.Content]=[]):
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
        exit(e.code)
    if resp.usage_metadata is None:
        raise RuntimeError("Failed API request.")
    return resp

def handle_function_call(calls:list[types.FunctionCall]):
    # list calling functions
    results = []
    if calls:
        for function_call in calls:
            func_result = call_function(function_call, is_verbose)
            if func_result.parts is None:
                raise Exception("Something went wrong during function call, result missing [parts]")
            if func_result.parts[0].function_response is None:
                raise Exception("Something went wrong during function call, result missing [function_response]")
            if func_result.parts[0].function_response.response is None:
                raise Exception("Something went wrong during function call, result missing [function_response.response]")
            results.extend(func_result.parts)
            verbose(f"-> {func_result.parts[0].function_response.response}")
    return results

def main():
    prompt = args.user_prompt
    usage.log_prompt(prompt)
    verbose(f"User prompt: {prompt}")
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    for count in range(MAX_LOOP):
        resp = generate(messages)
        if resp.candidates:
            messages.extend([x.content for x in resp.candidates])
        results = handle_function_call(resp.function_calls)
        messages.append(types.Content(role="user", parts=results))
    
        verbose(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}")
        verbose(f"Response tokens: {resp.usage_metadata.candidates_token_count}")
        usage.log(resp)
        if resp.text:
            print(f"Gemini: {resp.text}")
            break
    
    if count >= MAX_LOOP:
        print("Error: Maximum prompt loop reached")
        exit(1)
    
if __name__ == "__main__":
    main()
