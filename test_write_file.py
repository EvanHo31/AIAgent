from functions.write_file import write_file

def test(dir, file, content):
    print("\n--------------")
    print(f"Testing write_file({dir}, {file})")
    resp = write_file(dir, file, content)
    print(resp)

test("calculator", "lorem.txt", "wait, this isn't lorum ipsum")
test("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
test("calculator", "/tmp/temp.txt", "this should not be allowed")
