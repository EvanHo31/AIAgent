from functions.get_file_content import get_file_content

def test(dir, file):
    print("\n-------------")
    print(f"Testing get_file_content({dir}, {file})")
    content = get_file_content(dir, file)
    length = len(content)
    print(f"Length: {len(content)}")
    if 'lorem' in file:
        return    
    print(f"Content:\n{content}")

test('calculator', 'lorem.txt')
test('calculator', 'main.py')
test('calculator', 'pkg/calculator.py')
test('calculator', '/bin/cat')
test('calculator', '/pkg/doees_not_exist.py')