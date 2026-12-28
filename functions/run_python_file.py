import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None)->str:
    try:

        working_directory_abs_path = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_directory_abs_path, file_path))
        commonpath = os.path.commonpath([target_file_path, working_directory_abs_path])
        if commonpath != working_directory_abs_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        file_name = os.path.basename(target_file_path)
        extension = os.path.splitext(file_name)[1]
        if extension != ".py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file_path]
        if args:
            command.extend(args)

        completion = subprocess.run(
            command,
            cwd=working_directory_abs_path,
            capture_output=True,
            text=True,
            timeout=30
        )

        output_process = []

        if completion.returncode != 0:
            output_process.append(f"Process exited with code {completion.returncode}")
        if not completion.stdout and not completion.stderr:
            output_process.append("No output produced")
        else:
            if completion.stdout:
                output_process.append(f"STDOUT:\n{completion.stdout}")
            if completion.stderr:
                output_process.append(f"STDERR:\n{completion.stderr}")

        return "\n".join(output_process)

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "executes a python file, run it",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path of python file to run",
                },
                "args": {
                    "type": "array",
                    "items" : {"type": "string"},
                    "description": "optional arguments when running the python file"
                }
            },
            "required":["file_path"],   
        },
    },
}