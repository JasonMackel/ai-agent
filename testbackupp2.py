# python
from functions.get_file_content import get_file_content
from config import MAX_FILE_SIZE
# python
if __name__ == "__main__":
    # 1) current directory of calculator
    print("Result for current directory:")
    print(get_file_content("calculator", "main.py"))
    print()

    # 2) pkg directory
    print("Result for 'pkg' directory:")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print()

    # 3) absolute /bin (should error as outside)
    print("Result for '/bin' directory:")
    print(f"    {get_file_content("calculator", "/bin/cat")}")
    print()

    # 4) parent directory (should error as outside)
    print("Result for '../' directory:")
    print(f"    {get_file_content("calculator", "pkg/does_not_exist.py")}")
