import os

from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        working_directory_path = os.path.abspath(working_directory)
        target_directory = os.path.join(working_directory_path, directory)
        target_directory = os.path.normpath(target_directory)
        # print(os.path.commonpath([working_directory_path, target_directory]))
        target_directory_is_valid = (
            os.path.commonpath([working_directory_path, target_directory])
            == working_directory_path
        )
        if not target_directory_is_valid:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_directory):
            return f'Error: "{directory}" is not a directory'
        directory_contents = []
        for content in os.listdir(target_directory):
            # print(content)
            absolute_path = os.path.join(target_directory, content)
            content_metadata = f"- {content}: file_size={os.path.getsize(absolute_path)} bytes, is_dir={os.path.isdir(absolute_path)}"
            directory_contents.append(content_metadata)
        final_output = "\n".join(directory_contents)
        return final_output

    except:
        return "Error: Something falied."


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
