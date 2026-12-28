import os
def get_files_info(working_directory:str, directory:str = ".")-> str:
    try:
            
        working_directory_abs_path = os.path.abspath(working_directory)
        target_directory = os.path.join(working_directory_abs_path, directory)
        normalised_target_directory = os.path.normpath(target_directory)

        commonpath = os.path.commonpath([working_directory_abs_path, normalised_target_directory])
        if commonpath != working_directory_abs_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(normalised_target_directory):
            return f'Error: "{directory}" is not a directory'

        dirList = os.listdir(normalised_target_directory)
        files_info = []
        for item in dirList:
            item_path = os.path.join(normalised_target_directory, item)
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            files_info.append(f"- {item}: file_size={file_size} bytes, is_dir={is_dir}")
                
        return "\n".join(files_info)
    except Exception as e:
        return f"Error: {e}"
    
    
schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}