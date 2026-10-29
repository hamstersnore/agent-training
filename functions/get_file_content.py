import os
from config import CHARACTER_READ_LIMIT

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_working_directory: str = os.path.abspath(os.path.normpath(working_directory))

        abs_file_path: str = os.path.abspath(os.path.normpath(os.path.join(abs_working_directory, file_path)))

        if not checkFileWithinDirectory(abs_working_directory, abs_file_path):
            return f'Error:  Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(abs_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        file = open(abs_file_path)
        content = file.read(CHARACTER_READ_LIMIT)
        if file.read(1):
            content += f'[...File "{file_path}" truncated at {CHARACTER_READ_LIMIT} characters]'
        return content
    except Exception as err:
        return f'Error: {err}'

    



def checkFileWithinDirectory(directory_path: str, file_path: str) -> bool:
    
    return os.path.commonpath([directory_path, file_path]) == directory_path
    

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Returns the content of a file in a specified directory relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to get content from it, relative to the working directory",
                },
            },
            "required": ["file_path"]
        },
    },
}