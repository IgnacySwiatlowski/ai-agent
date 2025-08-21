import os
from google.genai import types

def get_files_info(working_directory, directory="."):

    full_path = os.path.join(working_directory, directory)
    full_path = os.path.abspath(full_path)

    abs_working_dir = os.path.abspath(working_directory)
    if not (full_path == abs_working_dir or full_path.startswith(abs_working_dir + os.sep)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'

    res = []
    for i in os.listdir(full_path):
        full_each_item = os.path.join(full_path, i)
        size = os.path.getsize(full_each_item)
        is_dir = os.path.isdir(full_each_item)
        res.append(f'- {i}: file_size={size} bytes, is_dir={is_dir}')
    return "\n".join(res)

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


    