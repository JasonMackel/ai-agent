# tests.py
from functions.get_file_content import get_file_content
from config import MAX_FILE_SIZE

def test_lorem_truncates():
    res = get_file_content("calculator", "lorem.txt")
    assert isinstance(res, str)

    trunc_note = f'[...File "lorem.txt" truncated at {MAX_FILE_SIZE} characters]'
    
    print(repr(res[-140:]))
    print(repr(trunc_note))

    assert res.endswith(trunc_note)

    assert len(res) == MAX_FILE_SIZE + len(trunc_note)

    # Optional: verify leading content is preserved
    with open("calculator/lorem.txt", "r") as f:
        expected_start = f.read(30)
    assert res.startswith(expected_start[:30])

if __name__ == "__main__":
    # simple runner
    test_lorem_truncates()
    print("ok")
