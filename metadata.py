import json
from pathlib import Path
from datetime import datetime
from pydantic import BaseModel, ValidationError
from google.genai import types

class Metadata(BaseModel):
    total_prompt_used:int = 0 
    total_response_used:int = 0
    usage_count:int = 0
    last_prompt_tokens:int = 0
    last_response_tokens:int = 0
    last_timestamp:str = None
    last_metadata:types.GenerateContentResponse = types.GenerateContentResponse()

class MetadataLog():
    def __init__(self):
        self.__filename = "metadata.json"
        self.data = Metadata()
        self.filepath = Path(self.__filename)
        self.create_file()
        if type(self.read()) is ValidationError:
            self.write()
            print(f"Overwriting {self.__filename}")
        print(f"Metadata logging is ready. Last used: {self.data.last_timestamp}")
    
    def log(self, resp:types.GenerateContentResponse):
        self.data.last_metadata = resp
        self.data.last_timestamp = datetime.now().isoformat()
        if resp.usage_metadata is None:
            print("[Warning] No usage metadata is found.")
            self.data.last_prompt_tokens = 0
            self.data.last_response_tokens = 0
        else:
            self.data.last_prompt_tokens = resp.usage_metadata.prompt_token_count
            self.data.last_response_tokens = resp.usage_metadata.candidates_token_count
            self.data.usage_count += 1
            self.data.total_prompt_used += self.data.last_prompt_tokens
            self.data.total_response_used += self.data.last_response_tokens
        self.write()
    
    def clear(self):
        self.data = Metadata()
        self.write()
        print(f"Reset {self.__filename}")
    
    def create_file(self):
        self.filepath.touch(exist_ok=True)
    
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

def main():
    resp = types.GenerateContentResponse()

    metadata = MetadataLog()
    metadata.log(resp)
    
if __name__ == "__main__":
    main()