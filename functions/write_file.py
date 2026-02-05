import os
from pathlib import Path


def write_file(working_directory, file_path, content):
    working_directory_path_abs = Path(
        os.path.abspath(os.path.normpath(working_directory))
    )
    file_path_abs = Path(os.path.join(working_directory_path_abs, Path(file_path)))
    print(working_directory_path_abs)
    print(file_path_abs)
    if working_directory_path_abs not in file_path_abs.parents:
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
