import os
from misc import valid_dir

def get_files_info(working_directory:str, directory:str="."):
    if type(directory) is not str:
        return f"Error: directory must be str"
    working_directory = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_directory, directory))
    is_target_dir = os.path.commonpath([working_directory, target_dir]) == working_directory
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    if not is_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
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