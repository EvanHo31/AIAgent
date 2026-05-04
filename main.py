import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors
from metadata import MetadataLog


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("Gemini API key not found.")

client = genai.Client(api_key=api_key)
ai_model = "gemini-2.5-flash"
metadata = MetadataLog()

def prompt(content:str):
    print(f"Sent: {content}")
    try:
        resp = client.models.generate_content(model=ai_model, contents=content)
    except errors.APIError as e:
        print(e.code)
        print(e.message)
        return
    print(f"Gemini: {resp.text}")
    print(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {resp.usage_metadata.candidates_token_count}")
    metadata.log(resp)

def main():
    prompt("Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")
    
    

if __name__ == "__main__":
    main()
