from functions.run_python_file import run_python_file

def test(dir, file, args=None):
    print("\n--------------")
    print(f"Testing run_python_file({dir}, {file}, {args})")
    resp = run_python_file(dir, file, args)
    print(resp)


test("calculator", "main.py")
test("calculator", "main.py", ["3 + 5"])
test("calculator", "tests.py")
test("calculator", "../main.py")
test("calculator", "nonexistent.py")
test("calculator", "lorem.txt")