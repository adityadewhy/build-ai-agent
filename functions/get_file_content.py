import os

MAX_CHARS = 10_000

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_directory_abs_path = os.path.abspath(working_directory)
        target_directory = os.path.join(working_directory_abs_path, os.path.dirname(file_path))
        normalised_target_directory = os.path.normpath(target_directory)

        commonpath = os.path.commonpath([working_directory_abs_path, normalised_target_directory])
        if commonpath != working_directory_abs_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string+=f"...File {file_path} truncated at {MAX_CHARS} characters"
        

    except Exception as e:
        print(f"Error: {e}")
