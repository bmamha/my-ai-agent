import os
from google.genai import types


def write_file(working_directory, file_path, content):
    absolute_path_working_directory = os.path.abspath(working_directory)
    file_path = os.path.abspath(
        os.path.join(absolute_path_working_directory, file_path)
    )
    if not file_path.startswith(absolute_path_working_directory):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(file_path):
        try:
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
        except Exception as e:
            return f"Error: {str(e)}"
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)
    except Exception as e:
        return f"Error: {str(e)}"

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="write content into file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="write content into file, relative to the working directory. If file already exists overwrite file",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write into the file. If the file does not exist, it will be created.",
            ),
        },
        required=["file_path", "content"],
    ),
)
