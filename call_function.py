# call_function.py

import os
from google.genai import types

# Import your actual functions
from .get_files_info import get_files_info
from .get_file_content import get_file_content
from .write_file import write_file
from .run_python_file import run_python_file


# Map: function name -> Python function
FUNCTION_MAP = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file,
}


def call_function(function_call_part, verbose=False):
    """
    Handles calling one of the tool functions based on a FunctionCall object.
    """

    function_name = function_call_part.name
    args = dict(function_call_part.args or {})   # Copy args (LLM provided)

    # Always inject working directory
    args["working_directory"] = "./calculator"

    # Optional verbose printing
    if verbose:
        print(f"Calling function: {function_name}({args})")
    else:
        print(f" - Calling function: {function_name}")

    # Validate function name
    if function_name not in FUNCTION_MAP:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    # Call the real function
    try:
        result = FUNCTION_MAP[function_name](**args)
    except Exception as exc:
        result = f"Error during function execution: {exc}"

    # Return structured tool response
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result},
            )
        ],
    )
