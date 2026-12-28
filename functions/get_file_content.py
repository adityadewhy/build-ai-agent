import os

MAX_CHARS = 10_000

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_directory_abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_directory_abs_path, file_path))

        commonpath = os.path.commonpath([working_directory_abs_path, target_file])
        if commonpath != working_directory_abs_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string+=f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'  

        return file_content_string
    except Exception as e:
        return f"Error: {e}"
 
schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "shows the content of a file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to show the content of, relative to the working directory",
                },
            },
            "required":["file_path"],
        },
    },
}