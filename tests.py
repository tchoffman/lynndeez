# tests.py
import unittest
from functions.run_python import run_python_file

# Update your tests.py file with these test cases, printing each result:
# run_python_file("calculator", "main.py") (should print the calculator's usage instructions)
# run_python_file("calculator", "main.py", ["3 + 5"]) (should run the calculator... which gives a kinda nasty rendered result)
# run_python_file("calculator", "tests.py")
# run_python_file("calculator", "../main.py") (this should return an error)
# run_python_file("calculator", "nonexistent.py") (this should return an error)

class TestRunPython(unittest.TestCase):
    def setUp(self):
        pass
    def test_run_python_file(self):
        result = run_python_file("calculator", "main.py")
        print(result)
    def test_run_python_file_with_args(self):
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(result)
    def test_run_different_python_file(self):
        result = run_python_file("calculator", "tests.py")
        print(result)
    def test_run_python_file_outside_directory(self):
        result = run_python_file("calculator", "../main.py")
        print(result)
    def test_run_python_file_nonexistent(self):
        result = run_python_file("calculator", "nonexistent.py")
        print(result)


if __name__ == "__main__":
    unittest.main()