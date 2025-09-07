# tests.py
import unittest
from functions.get_files_info import get_files_info


class TestGetFilesInfo(unittest.TestCase):
    def setUp(self):
        pass
    def test_get_files_info_for_current_directory(self):
        result = get_files_info("calculator", ".")
        print(result)
        self.assertRegex(result, r"Result for current directory:")
        self.assertRegex(result, r" - main.py: file_size=\d+ bytes, is_dir=False")
        self.assertRegex(result, r" - tests.py: file_size=\d+ bytes, is_dir=False")
        self.assertRegex(result, r" - pkg: file_size=\d+ bytes, is_dir=True")

    def test_get_files_info_for_subdirectory(self):
        result = get_files_info("calculator", "pkg")
        print(result)
        self.assertRegex(result, r"Result for pkg directory:")
        self.assertRegex(result, r" - render.py: file_size=\d+ bytes, is_dir=False")
        self.assertRegex(result, r" - calculator.py: file_size=\d+ bytes, is_dir=False")
    
    def test_get_files_info_for_missing_directory(self):
        result = get_files_info("calculator", "/bin")
        print(result)
        self.assertRegex(result, r"Result for '/bin' directory:")
        self.assertRegex(result, r"Error: Cannot list '/bin' as it is outside the permitted working directory")

    def test_get_files_info_for_invalid_directory(self):
        result = get_files_info("calculator", "../")
        print(result)
        self.assertRegex(result, r"Result for '../' directory:")
        self.assertRegex(result, r"Error: Cannot list '../' as it is outside the permitted working directory")

if __name__ == "__main__":
    unittest.main()