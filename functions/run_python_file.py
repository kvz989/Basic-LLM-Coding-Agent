import os
import subprocess

from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    working_directory_path_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.normpath(
        os.path.join(working_directory_path_abs, file_path)
    )
    if (
        os.path.commonpath([working_directory_path_abs, file_path_abs])
        != working_directory_path_abs
    ):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(file_path_abs):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if str(file_path_abs)[-2:] != "py":
        return f'Error: "{file_path}" is not a Python file'
    command = ["uv", "run", file_path_abs]
    if args:
        command.extend(args)
    output = ""
    try:
        completed_process = subprocess.run(
            command,
            capture_output=True,
            cwd=working_directory_path_abs,
            timeout=30,
            text=True,
        )

        if completed_process.returncode:
            output += f"Process exited with code {completed_process.returncode} \n"
        if completed_process.stdout == "" and completed_process.stderr == "":
            output += "No outputt produced"
        else:
            output += f"STDOUT: {completed_process.stdout}"
            output += f"STDERR: {completed_process.stderr}"

    except:
        return "Error: Subprocess Failed"

    return output


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs the specified python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="working directory",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING, description="relative path of python file"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="list of arguments for python file",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
        required=["file_path"],
    ),
)
