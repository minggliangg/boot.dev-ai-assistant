import os
import subprocess


def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        absolute_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_working_dir = (
            os.path.commonpath([working_dir_abs, absolute_file_path]) == working_dir_abs
        )

        if not valid_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(absolute_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", absolute_file_path]

        if args:
            command.extend(args)

        completed_process = subprocess.run(
            command, capture_output=True, text=True, timeout=30, cwd=working_dir_abs
        )

        output = []

        if completed_process.stdout:
            output.append(f"STDOUT: {completed_process.stdout}")

        if completed_process.stderr:
            output.append(f"STDERR: {completed_process.stderr}")

        if completed_process.returncode != 0:
            output.append(f"Process exited with code {completed_process.returncode}")

        if not output:
            return "No output produced"

        return "\n".join(output)

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Execute a Python file with optional command-line arguments",
        "parameters": {
            "type": "object",
            "required": ["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                        "description": "Optional command-line arguments to pass to the Python file",
                    },
                    "description": "Optional list of command-line arguments to pass to the Python file",
                },
            },
        },
    },
}
