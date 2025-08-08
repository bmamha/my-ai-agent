import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    absolute_path_working_directory = os.path.abspath(working_directory)
    absolute_file_path = os.path.abspath(
        os.path.join(absolute_path_working_directory, file_path)
    )
    if not absolute_file_path.startswith(absolute_path_working_directory):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(absolute_file_path):
        return f'Error: File "{file_path}" not found.'
    if not absolute_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        commands = ["python", absolute_file_path]
        if args:
            commands.extend(args)

        result = subprocess.run(
            commands,
            cwd=absolute_path_working_directory,
            capture_output=True,
            text=True,
            timeout=30,
        )
        output = []

        if result.stdout:
            output.append(f"STDOUR:\n{result.stdout}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr}")

        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")

        return "\n".join(output) if output else "No output produced."

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run python file and return output, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Run the specified python file in the working directory. If the fi`le does not exist or is not a python file, an error is returned.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)
