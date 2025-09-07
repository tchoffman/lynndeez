import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    target_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    
    if not target_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_file_path):
        return f'Error: File "{file_path}" not found.'

    if not target_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'


    try:
        command = ["python3", target_file_path] + args
        completed_process = subprocess.run(command, cwd=abs_working_dir, capture_output=True, text=True, timeout=30)
        stdout = completed_process.stdout.strip()
        stderr = completed_process.stderr.strip()
        if completed_process.returncode != 0:
            return f'STDOUT: {stdout}\nSTDERR: {stderr}\nProcess exited with code {completed_process.returncode}'
        return f'STDOUT: {stdout}\nSTDERR: {stderr}' if stdout or stderr else 'No output produced.'
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file with optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Arguments to pass to the Python file.",
                ),
            ),
        },
    ),
)
