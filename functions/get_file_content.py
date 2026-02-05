import os
from pathlib import Path

import config


def get_file_content(working_directory, file_path):
    file_path = f"{working_directory}/" + file_path
    working_directory_path_abs = os.path.abspath(os.path.normpath(working_directory))
    file_path_abs = os.path.abspath(os.path.normpath(file_path))
    if Path(working_directory_path_abs) not in Path(file_path_abs).parents:
        print(working_directory_path_abs)
        print(file_path_abs)
        for p in Path(file_path_abs).parents:
            print(p)
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(file_path):
        return f'Error: File not found of is not a regular file: "{file_path}"'
    try:
        file = open(file_path_abs)
        file_content = file.read(config.MAX_CHARS)
        if file.read(1):
            file_content += (
                f'[...File "{file_path}" truncated at {config.MAX_CHARS} characters]'
            )
        file.close()
        return file_content
    except:
        return "Error: File Read"
