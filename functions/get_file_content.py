import os
from config import MAX_FILE_SIZE
from google.genai import types



schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of a single file by relative path.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path to the file to read from the working directory.",
            ),
        },
        required=["file_path"],
    ),
)




def get_file_content(working_directory, file_path):
    """
    Return a formatted string describing the reading a file's content
    relative to `working_directory`. If the path escapes the working
    directory or any error occurs, return a string starting with 'Error:'.
    """
    try:
        wd_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(os.path.join(wd_abs, file_path))

        wd_abs_with_sep = wd_abs if wd_abs.endswith(os.sep) else wd_abs + os.sep

        if not (target_abs == wd_abs or target_abs.startswith(wd_abs_with_sep)):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
   
        # Ensure the path points to a file
        if not os.path.isfile(target_abs):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read the file
        with open(target_abs, "r") as f:
            file_content_string = f.read(MAX_FILE_SIZE + 1)

        if len(file_content_string) > MAX_FILE_SIZE:
            file_content_string = file_content_string[:MAX_FILE_SIZE] + f'[...File "{file_path}" truncated at {MAX_FILE_SIZE} characters]'
        
        return file_content_string

    except FileNotFoundError:
        return f'Error: File "{file_path}" not found'
    except PermissionError:
        return f'Error: Permission denied for file "{file_path}"'
    except OSError as e:
        return f'Error: {e}'