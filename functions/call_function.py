from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file
from google.genai import types

def call_function(function_call_part, verbose=False):
    if verbose == True:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    function_dispatch = {}
    function_dispatch["get_file_content"] = get_file_content
    function_dispatch["get_files_info"] = get_files_info
    function_dispatch["run_python_file"] = run_python_file
    function_dispatch["write_file"] = write_file
    function_call_part.args["working_directory"] = "./calculator"

    if function_call_part.name not in function_dispatch:
        return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"error": f"Unknown function: {function_call_part.name}"},
            )
        ]
        )
    else:
        func_to_call = function_dispatch[function_call_part.name]
        return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"result": func_to_call(**function_call_part.args)},
            )
        ]
)

