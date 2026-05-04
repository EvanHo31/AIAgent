import os
from misc import valid_dir, resolve_dir
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory:str, directory:str="."):
    try:
        target_dir = resolve_dir(working_directory, directory)
    except ValueError:
        return f"Error: directory must be str"
    except Exception as e:
        if str(e) == "Not permitted":
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        return f"Error: {e}"

    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'

    dirs:list[str] = os.listdir(target_dir)
    files_info = ""
    for dir in dirs:
        if not valid_dir(dir):
            continue
        path = os.path.join(target_dir, dir)
        size = os.path.getsize(path)
        is_dir = os.path.isdir(path)
        files_info += f"\n- {dir}: file_size={size} bytes, is_dir={is_dir}"
    return files_info