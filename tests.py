# tests.py

from functions.run_python_file import run_python_file

def run_tests():
    # Test 1: Run main.py without arguments (should show usage instructions)
    print('Result for run_python_file("calculator", "main.py"):')
    result = run_python_file("calculator", "main.py")
    print(result)
    print()

    # Test 2: Run main.py with expression argument
    print('Result for run_python_file("calculator", "main.py", ["3 + 5"]):')
    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print(result)
    print()

    # Test 3: Run tests.py inside calculator directory
    print('Result for run_python_file("calculator", "tests.py"):')
    result = run_python_file("calculator", "tests.py")
    print(result)
    print()

    # Test 4: Attempt to execute outside working directory
    print('Result for run_python_file("calculator", "../main.py"):')
    result = run_python_file("calculator", "../main.py")
    print(result)
    print()

    # Test 5: Attempt to execute missing file
    print('Result for run_python_file("calculator", "nonexistent.py"):')
    result = run_python_file("calculator", "nonexistent.py")
    print(result)
    print()

    # Test 6: Attempt to execute non-Python file
    print('Result for run_python_file("calculator", "lorem.txt"):')
    result = run_python_file("calculator", "lorem.txt")
    print(result)
    print()

if __name__ == "__main__":
    run_tests()

