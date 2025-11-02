import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        full_path = os.path.join(working_directory, file_path)
        dir_abs_path = os.path.abspath(full_path)
        work_dir_abs_path = os.path.abspath(working_directory)
        if not dir_abs_path.startswith(work_dir_abs_path):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.exists(full_path):
            return f'Error: File "{file_path}" not found.'
        res = subprocess.run(['./' + full_path] + args, shell=True, capture_output=True, timeout=30)
        print('before')
        if res.stdout == None:
            return "No output produced."
        print('AFTER', res.stdout, res.stderr)
        return f'STDOUT: {res.stdout}, STDERR: {res.stderr}' + f'Process exited with code {res.returncode}' if res.returncode != 0 else ''

    except Exception as e:
        return f"Error: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python script and outputs its stdout and stderr.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to file, relative to the working directory.",
            ),
        },
    ),
)
