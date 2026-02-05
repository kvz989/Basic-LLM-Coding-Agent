import os

from google.genai import types


def write_file(working_directory, file_path, content):
    working_directory_path_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.normpath(
        os.path.join(working_directory_path_abs, file_path)
    )
    if (
        os.path.commonpath([working_directory_path_abs, file_path_abs])
        != working_directory_path_abs
    ):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(file_path_abs):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    os.makedirs(os.path.dirname(file_path_abs), exist_ok=True)
    try:
        file = open(file_path_abs, "w")
        file.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )

    except:
        return "Error: File Write"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the specified content to a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="working directory",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="relative path of file to be written to",
            ),
            "content": types.Schema(
                type=types.Type.STRING, description="content to write to file"
            ),
        },
        required=["file_path", "content"],
    ),
)
