import os
from google.genai import types   # <-- required for FunctionDeclaration

def get_files_info(working_directory, directory="."):
    try:
        target_path = os.path.join(working_directory, directory)
        target_realpath = os.path.realpath(target_path)
        working_realpath = os.path.realpath(working_directory)

        if not target_realpath.startswith(working_realpath):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_realpath):
            return f'Error: "{directory}" is not a directory'

        items = []

        for entry in os.listdir(target_realpath):
            entry_path = os.path.join(target_realpath, entry)

            try:
                is_dir = os.path.isdir(entry_path)
                size = os.path.getsize(entry_path) if not is_dir else 4096
                items.append(f'- {entry}: file_size={size} bytes, is_dir={is_dir}')
            except Exception as e:
                return f"Error: {str(e)}"

        return "\n".join(items)

    except Exception as e:
        return f"Error: {str(e)}"

# --- Schema for Gemini ---
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory to list, relative to working directory.",
            ),
        },
    ),
)

# List of available tools
#available_functions = types.Tool(
#    function_declarations=[schema_get_files_info]
#)


# We deleted a 3 lines "Add the available_functions to the client.models.generate_content call as the tools parameter." from CH3 Function Calling & L2 Function Declaration