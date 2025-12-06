# run_python_file.py

import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    try:
        # Resolve absolute paths
        working_directory = os.path.abspath(working_directory)
        target_path = os.path.abspath(os.path.join(working_directory, file_path))

        # Check if inside working directory
        if not target_path.startswith(working_directory):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # Check if file exists
        if not os.path.isfile(target_path):
            return f'Error: File "{file_path}" not found.'

        # Check extension
        if not target_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'

        # Build command
        command = ["python", target_path] + args

        # Run subprocess
        completed_process = subprocess.run(
            command,
            cwd=working_directory,
            capture_output=True,
            text=True,
            timeout=30
        )

        stdout = completed_process.stdout.strip()
        stderr = completed_process.stderr.strip()

        output_parts = []

        if stdout:
            output_parts.append(f"STDOUT:\n{stdout}")
        if stderr:
            output_parts.append(f"STDERR:\n{stderr}")

        # If no output at all
        if not stdout and not stderr:
            return "No output produced."

        # If non-zero exit code, append message
        if completed_process.returncode != 0:
            output_parts.append(f"Process exited with code {completed_process.returncode}")

        return "\n\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file with optional arguments and returns its stdout and stderr output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="List of string arguments passed to the Python file.",
                items=types.Schema(type=types.Type.STRING),
                nullable=True,
            ),
        },
        required=["file_path"],
    ),
)

