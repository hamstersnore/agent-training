import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)        
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        if not os.path.isdir(target_dir):
                return f'Error: "{directory}" is not a directory'
        dir_name = ""
        if directory == ".":
            dir_name = "current"
        else:
            dir_name = f"'{directory}'"
        output = f"Result for {dir_name} directory:\n"
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return output + f"Error: Cannot list \"{directory}\" as it is outside the permitted working directory"
        else:
            dir_list = os.listdir(target_dir)
            if len(dir_list) > 0:
                for i in dir_list:
                    output += f'- {i}: file_size={os.path.getsize(target_dir+'/'+i)} bytes, is_dir={os.path.isdir(target_dir+'/'+i)}\n'
        
        return output
        
    except Exception as e:
        return f'Error: {e}'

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