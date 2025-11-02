import os
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        full_path = os.path.join(working_directory, file_path)
        dir_abs_path = os.path.abspath(full_path)
        work_dir_abs_path = os.path.abspath(working_directory)
        if not dir_abs_path.startswith(work_dir_abs_path):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(full_path, "r") as f:
            file_content_string = f.read(10000)

        return file_content_string + (f'[...File "{file_path}" truncated at 10000 characters]' if os.path.getsize(full_path) > 10000 else '')

    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists content of the specified file, truncated at 10000 chars, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path.",
            ),
        },
    ),
)
