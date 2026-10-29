import subprocess
import os

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_working_dir: str = os.path.abspath(working_directory)
        abs_file_path: str = os.path.abspath(os.path.join(abs_working_dir, os.path.normpath(file_path)))

        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not abs_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_file_path]

        if args != None and len(args) > 0:
            command.extend(args)
        
        result = subprocess.run(command, capture_output=True, text=True, timeout=30)

        response: str = ""

        if result.returncode != 0:
            response += f'Process exited with code {result.returncode}\n'
        
        if result.stderr == "" and result.stdout == "":
            response += f'No output produced\n'
        else:
            if result.stderr != "":
                response += f'STDERR: {result.stderr}'
            if result.stdout != "":
                response += f'STDOUT: {result.stdout}'

        return response
    except Exception as ex:
        return f"Error: executing Python file: {ex}. {ex.with_traceback()}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes/runs python file with optional arguments",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path, relative to the working directory (default is the working directory itself)",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"]
        },
    },
}