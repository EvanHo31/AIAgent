from functions.get_files_info import get_files_info

def test(dir, target):
    print("\n----------------------")
    print(f"Testing get_files_info(\"{dir}\", \"{target}\")")
    info = get_files_info(dir, target)
    print(info)

test("calculator", '.')
test("calculator", 'pkg')
test("calculator", '/bin')
test("calculator", '../')
test("calculator", 12)
test(123, 12)
