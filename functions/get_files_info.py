import os
from google.genai import types

def format_file(path):
    def format(f):
        is_dir = os.path.isdir(path+"/"+f)
        size = os.path.getsize(path+"/"+f)
        return f"- {f}: file_size={size} bytes, is_dir={is_dir}"
    return format

def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)
        dir_abs_path = os.path.abspath(full_path)
        work_dir_abs_path = os.path.abspath(working_directory)
        if not dir_abs_path.startswith(work_dir_abs_path):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'
        ls = "\n".join(map(format_file(full_path), os.listdir(full_path)))
        return ls
    except Exception as e:
        return f"Error: {e}"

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
