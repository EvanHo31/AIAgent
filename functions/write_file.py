import os
from misc import resolve_dir
from google.genai import types

schema_write_file= types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites text content to a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=['file_path', 'content'],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to list files from, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text content to be written to the specified file path",
            )
        },
    ),
)

def write_file(working_directory, file_path, content):
    try:
        target_file = resolve_dir(working_directory, file_path)
    except ValueError:
        return f"Error: file_path must be str"
    except Exception as e:
        if str(e) == "Not permitted":
            return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'
        return f"Error: {e}"
    
    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    try:
        parent = os.path.dirname(target_file)
        os.makedirs( parent, exist_ok=True)
    except FileExistsError:
        print(f"{parent} exist already")
    
    with open(target_file, 'w') as f:
        try:
            f.write(content)
        except Exception as e:
            return f"Error: {e}"
        f.close()
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'