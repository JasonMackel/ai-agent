# python
from functions.get_files_info import get_files_info
from functions.get_file_content import get_files_content

# python
if __name__ == "__main__":
    # 1) current directory of calculator
    print("Result for current directory:")
    print(get_files_info("calculator", "."))
    print()

    # 2) pkg directory
    print("Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
    print()

    # 3) absolute /bin (should error as outside)
    print("Result for '/bin' directory:")
    print(f"    {get_files_info('calculator', '/bin')}")
    print()

    # 4) parent directory (should error as outside)
    print("Result for '../' directory:")
    print(f"    {get_files_info('calculator', '../')}")

 