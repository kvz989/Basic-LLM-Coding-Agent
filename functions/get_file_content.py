import os

import config


def get_file_content(working_directory, file_path):
    working_directory_path_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.normpath(
        os.path.join(working_directory_path_abs, file_path)
    )
    if (
        os.path.commonpath([working_directory_path_abs, file_path_abs])
        != working_directory_path_abs
    ):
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
