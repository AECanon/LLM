# get_file_content.py

import os

from google.genai import types
from config import MAX_FILE_LENGTH   # you said this is defined in config.py

def get_file_content(working_directory, file_path):
    try:
        # Resolve absolute paths
        working_directory = os.path.abspath(working_directory)
        target_path = os.path.abspath(os.path.join(working_directory, file_path))

        # Check if inside working directory
        if not target_path.startswith(working_directory):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Check if path is a regular file
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read the file
        with open(target_path, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()

        # Truncate if too long
        if len(content) > MAX_FILE_LENGTH:
            content = content[:MAX_FILE_LENGTH] + f'\n[...File "{file_path}" truncated at {MAX_FILE_LENGTH} characters].'

        return content

    except Exception as e:
        return f"Error: {str(e)}"



schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the contents of a file, truncated if it exceeds the maximum allowed length.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)

