import textwrap
from pathlib import Path
from datetime import datetime
from pydantic import BaseModel, ValidationError
from google.genai import types


class Metadata(BaseModel):
    total_prompt_used:int = 0 
    total_response_used:int = 0
    usage_count:int = 0
    last_response:str = ""
    last_prompt_tokens:int = 0
    last_response_tokens:int = 0
    last_timestamp:str = None
    last_metadata:types.GenerateContentResponse = types.GenerateContentResponse()

class UsageLog():
    def __init__(self):
        self.__filename = "metadata.json"
        self.__respfile = "aichat.txt"
        self.data = Metadata()
        self.filepath = Path(self.__filename)
        self.resppath = Path(self.__respfile)
        self.create_file()
        if type(self.read()) is ValidationError:
            self.write()
            print(f"Overwriting {self.__filename}")
        print(f"Metadata logging is ready. Last used: {self.data.last_timestamp}")
    
    def log(self, resp:types.GenerateContentResponse):
        self.data.last_metadata = resp
        self.data.last_timestamp = datetime.now().isoformat()
        if resp.usage_metadata is None:
            print("[Warning] No usage metadata is found")
            self.data.last_prompt_tokens = 0
            self.data.last_response_tokens = 0
        else:
            self.data.last_prompt_tokens = resp.usage_metadata.prompt_token_count
            self.data.last_response_tokens = resp.usage_metadata.candidates_token_count
            self.data.usage_count += 1
            self.data.total_prompt_used += self.data.last_prompt_tokens
            self.data.total_response_used += self.data.last_response_tokens
        self.write()
        self.__record_chat(resp.text, resp.function_calls)
    
    def log_prompt(self, message):
        message = self.__wrap_text(message)
        chat = f"\n-----------------\nUser: {message}\n"
        with self.resppath.open('a') as f:
            f.write(chat)
            f.close()

    def __record_chat(self, resp, funcalls):
        prompt = self.__wrap_text(prompt)
        resp = self.__wrap_text(resp)
        chat = ""
        if funcalls:
            for call in funcalls:
                chat += f"Tool: {call.name}({call.args})\n"
        if resp:
            chat += f"Gemini: {resp}"
        if chat == "":
            chat += f"Error: No response"
        
        with self.resppath.open('a') as f:
            f.write(chat)
            f.close()

    def __wrap_text(self, text:str, maxchar:int = 120):
        lines = textwrap.wrap(text, maxchar)
        return '\n'.join(lines)
    
    def clear(self):
        self.data = Metadata()
        self.write()
        print(f"Reset {self.__filename}")
    
    def create_file(self):
        self.filepath.touch(exist_ok=True)
        self.resppath.touch(exist_ok=True)
    
    def write(self):
        json_content = self.data.model_dump_json(indent=2)
        with self.filepath.open('w') as f:
            f.write(json_content)
            f.close()

    def read(self):
        with self.filepath.open('r') as f:
            content = f.read()
            try:
                self.data = self.data.model_validate_json(json_data=content)
            except ValidationError as e:
                print(f"[Warning] Invalid json format found in {self.__filename}")
                return e
            f.close()

def test_usagelog():
    resp = types.GenerateContentResponse()
    metadata = UsageLog()
    metadata.log(resp)

def test_wraptext():
    text = "Boot.dev excels as a learning platform for backend development by offering a highly practical, project-based curriculum that deeply emphasizes core computer science fundamentals like data structures, algorithms, and system design, utilizing languages such as Python and Go. Its interactive, gamified environment provides immediate feedback on coding challenges, fostering a hands-on learning experience that builds a robust understanding beyond just frameworks, effectively preparing students for real-world technical interviews and successful careers in backend engineering."
    wrapped = textwrap.wrap(text, width=120)
    print('\n'.join(wrapped))

def main():
    test_wraptext()


if __name__ == "__main__":
    main()