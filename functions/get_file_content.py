import os
from config import MAX_CHARS
from misc import valid_dir

def get_file_content(working_directory, file_path):
    if type(file_path) is not str:
        return f"Error: file_path must be str"
    
    working_directory = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_directory, file_path))
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    is_target_file = os.path.commonpath([working_directory, target_file]) == working_directory
    if not is_target_file or not valid_dir(target_file):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    with open(target_file, 'r') as f:
        file_content = f.read(MAX_CHARS)
        # After reading the first MAX_CHARS...
        if f.read(1):
            file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_content

