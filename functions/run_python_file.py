import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes the Python script from the file provided.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to be executed, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="Optional list of argumets to pass to the Python script",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory)
    target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_file = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs

    if not valid_target_file:
        print(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
    
    elif not os.path.isfile(target_file_path):
        print(f'Error: "{file_path}" does not exist or is not a regular file')

    elif not target_file_path.endswith(".py"):
        print(f'Error: "{file_path}" is not a Python file')
    
    else:
        command = ["python", target_file_path]
        if args:
            command.extend(args)
        try:
            exec = subprocess.run(
                command,
                cwd=working_dir_abs,
                capture_output=True,
                text=True,
                timeout=30
            )
            if exec.returncode != 0:
                print(f"Process exited with code {exec.returncode}")
            if not exec.stdout and not exec.stderr:
                print("No output produced")
            print(f"STDOUT: {exec.stdout}, STDERR: {exec.stderr}")
        except Exception as e:
            print(f"Error: executing Python file: {e}")
