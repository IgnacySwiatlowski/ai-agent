import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)
    full_path = os.path.abspath(full_path)

    abs_working_dir = os.path.abspath(working_directory)
    if not (full_path == abs_working_dir or full_path.startswith(abs_working_dir + os.sep)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(full_path):
        return f'Error: File "{file_path}" not found.'

    if not full_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    command = ["python", file_path]
    command.extend(args)

    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=30, cwd=working_directory)
        if not result.stdout.strip() and not result.stderr.strip():
            return f"No output produced."
        if result.returncode != 0:
            return f"STDOUT: {result.stdout} STDERR: {result.stderr}. Process exited with code {result.returncode}"
        return f"STDOUT: {result.stdout} STDERR: {result.stderr}"

    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Always use this function to execute a Python script located in the given directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file that should be executed.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optionals list of arguments user can apply",
                items=types.Schema(type=types.Type.STRING)
            ),
        },
    ),
)
        

