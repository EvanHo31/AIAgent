import os
import subprocess
from misc import resolve_dir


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

