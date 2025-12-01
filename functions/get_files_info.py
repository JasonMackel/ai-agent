import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    """
    Return a formatted string describing the contents of `directory`
    relative to `working_directory`. If the path escapes the working
    directory or any error occurs, return a string starting with 'Error:'.
    """
    try:
        wd_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(os.path.join(wd_abs, directory))

        # Ensure path is inside working_directory
        if os.path.commonpath([wd_abs, target_abs]) != wd_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Ensure the path is actually a directory
        if not os.path.isdir(target_abs):
            return f'Error: "{directory}" is not a directory'

        # Build formatted output
        result_lines = []
        for name in sorted(os.listdir(target_abs)):
            entry_path = os.path.join(target_abs, name)
            is_dir = os.path.isdir(entry_path)
            size = os.path.getsize(entry_path)  # works for files/dirs
            result_lines.append(f'- {name}: file_size={size} bytes, is_dir={is_dir}')
        return "\n".join(result_lines)

    except FileNotFoundError:
        return f'Error: Directory "{directory}" not found'
    except PermissionError:
        return f'Error: Permission denied for directory "{directory}"'
    except OSError as e:
        return f'Error: {e}'