import os
from misc import resolve_dir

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