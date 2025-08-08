import os
from functions.config import MAX_CHARS
from google.genai import types


def get_file_content(working_directory, file_path):
    try:
        absolute_path_working_directory = os.path.abspath(working_directory)
        file_path = os.path.abspath(
            os.path.join(absolute_path_working_directory, file_path)
        )
        if not file_path.startswith(absolute_path_working_directory):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        file_size = os.path.getsize(file_path)
        if file_size > MAX_CHARS:
            os.truncate(file_path, MAX_CHARS)

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read(MAX_CHARS)
            file_size = os.path.getsize(file_path)
            if file_size > MAX_CHARS:
                content += f"\n\n[...truncated to {MAX_CHARS} characters...]"

            return content

    except Exception as e:
        return f"Error: {str(e)}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Read and return the first {MAX_CHARS} contents of a file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Read a file, relative to the working directory. If not file, nothing to read.",
            ),
        },
        required=["file_path"],
    ),
)
