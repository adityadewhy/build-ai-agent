import os
def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_directory_abs_path = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_directory_abs_path, file_path))
        commonpath = os.path.commonpath([working_directory_abs_path, target_file_path])
        if commonpath != working_directory_abs_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        parent_dir = os.path.dirname(target_file_path)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)

        with open(target_file_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"

schema_write_file = {
    "type" : "function",
    "function" : {
        "name" : "write_file",
        "description" : "write content to a file, given its file path",
        "parameters" : {
            "type" : "object",
            "properties" : {
                "file_path" : {
                    "type" : "string",
                    "description" : "file path to be written on",
                },
                "content" : {
                    "type" : "string",
                    "description" : "content to write on the file"
                },
            },
            "required" : ["file_path", "content"],
        }
    }
}