import os
from config import MAX_CHARS
from misc import resolve_dir
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets a file's content in a specified file path relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        target_file = resolve_dir(working_directory, file_path)
    except ValueError:
        return f"Error: file_path must be str"
    except Exception as e:
        if "Not permitted" in str(e):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        return f"Error: {e}"

    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    with open(target_file, 'r') as f:
        file_content = f.read(MAX_CHARS)
        # After reading the first MAX_CHARS...
        if f.read(1):
            file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_content

