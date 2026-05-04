import os

def valid_dir(dir:str):
    dir = dir.split('/')[-1]

    if "__" in dir or '/.' in dir:
        return False
    return True

def resolve_dir(wdir, dir) -> str:
    if type(dir) is not str:
        raise ValueError("Invalid input")
    
    wdir = os.path.abspath(wdir)
    target_dir = os.path.normpath(os.path.join(wdir, dir))
    is_target_dir = os.path.commonpath([wdir, target_dir]) == wdir
    
    if not is_target_dir or not valid_dir(target_dir):
        print(target_dir)
        raise Exception("Not permitted")
    return target_dir