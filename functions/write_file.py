import os
from google.genai import types



schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes text to a file at the given relative path, creating or overwriting it.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path to the file to write within the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Exact text content to write to the file.",
            ),
        },
        required=["file_path", "content"],
    ),
)

def write_file(working_directory, file_path, content):
   

    wd_abs = os.path.abspath(working_directory)
    target_abs = os.path.abspath(os.path.join(wd_abs, file_path))

    if os.path.commonpath([wd_abs, target_abs]) != wd_abs:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        file_dir = os.path.dirname(target_abs)
        os.makedirs(file_dir, exist_ok=True)


        with open(target_abs, "w", encoding="utf-8") as f:
            f.write(content)
            
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except (PermissionError, OSError) as e:
        return f"Error: {e}"
