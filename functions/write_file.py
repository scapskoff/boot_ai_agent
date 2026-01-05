import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the content to the file path to which is supplied in the file_path parameter relative to the working directory. Creates the file if it doesn't exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    working_dir_abs = os.path.abspath(working_directory)
    target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_file = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs

    if not valid_target_file:
        print(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
    
    elif os.path.isdir(target_file_path):
        print(f'Error: Cannot write to "{file_path}" as it is a directory')

    else:
        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)
        with open(target_file_path, "w") as f:
            f.write(content)
        print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')