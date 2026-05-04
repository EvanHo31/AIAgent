import os
import subprocess
from misc import resolve_dir
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a python file in a specified directory relative to the working directory, returns string output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the target python file, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="List of arguments to be passed to the executing python file, default is None",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Individual argument to be passed to the executing python file"
                )
            )
        },
    ),
)


def run_python_file(working_directory, file_path, args=None):
    try:
        target_file = resolve_dir(working_directory, file_path)
    except ValueError:
        return f"Error: file_path must be str"
    except Exception as e:
        if str(e) == "Not permitted":
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        return f"Error: {e}"
    
    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    file_ext = target_file[-3:]
    if file_ext != ".py":
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", target_file]
    if type(args) is list:
        command.extend(args)
    elif args is not None:
        return f"Error: args must be a list of str"

    try:
        completed:subprocess.CompletedProcess = subprocess.run(
            command,
            cwd= working_directory,
            text= True,
            timeout=30,
            capture_output= True
        )
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
    result = ""
    if completed.returncode != 0:
        result += f"Process exited with code {completed.returncode}\n"
    if not completed.stderr and not completed.stdout:
        result += "No output produced"
    if completed.stdout:
        result += f"STDOUT:\n{completed.stdout}"
    if completed.stderr:
        result += f"STDERR:\n{completed.stderr}"

    return result

