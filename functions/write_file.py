import os
from google.genai import types

def write_file(working_directory, file_path, content):
    full_path = os.path.join(working_directory, file_path)
    full_path = os.path.abspath(full_path)

    abs_working_dir = os.path.abspath(working_directory)
    if not (full_path == abs_working_dir or full_path.startswith(abs_working_dir + os.sep)):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        name_of_dir = os.path.dirname(full_path)
        os.makedirs(name_of_dir, exist_ok=True)
        with open(full_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{full_path}" ({len(content)} characters written)'
            
    except Exception as e:
        return f'Error: {e}'
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Use this function to create or overwrite a file with specific content.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path (absolute or relative) to the file that should be written to.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content of what is supposed to be writen into a file.",
            ),
        },
    ),
)