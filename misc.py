def valid_dir(dir:str):
    dir = dir.split('/')[-1]

    if "__" in dir or dir[0] == '.':
        return False
    return True