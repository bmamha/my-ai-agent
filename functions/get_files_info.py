import os
from google.genai import types


def get_files_info(working_directory, directory=None):
    try:
        absolute_path_working_directory = os.path.abspath(working_directory)
        full_path = (
            os.path.abspath(os.path.join(absolute_path_working_directory, directory))
            if directory
            else absolute_path_working_directory
        )

        if not full_path.startswith(absolute_path_working_directory):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'

        result = f"Results for '{directory}':\n"
        for file in os.listdir(full_path):
            file_path = os.path.join(full_path, file)
            file_info = f"{file}: file_size={os.path.getsize(file_path)} bytes, is_dir={os.path.isdir(file_path)}\n"
            result += file_info
        return result
    except Exception as e:
        return f"Error: {str(e)}"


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
