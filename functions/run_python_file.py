import os
import subprocess
import sys
from google.genai import types



schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file by relative path with optional string arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path to the Python file to execute within the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of string arguments to pass to the script.",
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=None):
    if args is None:
        args = []
    try:
        wd_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(os.path.join(wd_abs, file_path))

        if os.path.commonpath([wd_abs, target_abs]) != wd_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        # Ensure the path points to a file
        if not os.path.isfile(target_abs):
            return f'Error: File "{file_path}" not found.'
        
        if not target_abs.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'

        cmd = [sys.executable, target_abs]
        if args:
            if isinstance(args, list):
                    cmd.extend([str(a) for a in args])
            else:
                    cmd.append(str(args))

        # 5) Run with timeout, capture both streams, set cwd
        completed = subprocess.run(
                cmd,
                cwd=wd_abs,
                capture_output=True,
                text=True,
                timeout=30,
            )

            # 6) Format output
        chunks = []
        if completed.stdout:
                chunks.append(f"STDOUT:\n{completed.stdout.strip()}")
        if completed.stderr:
                chunks.append(f"STDERR:\n{completed.stderr.strip()}")
        if completed.returncode != 0:
                chunks.append(f"Process exited with code {completed.returncode}")
        if not chunks:
                return "No output produced."
        return "\n".join(chunks)

    except Exception as e:
        return f"Error: executing Python file: {e}"    