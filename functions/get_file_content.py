import os

from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_working_dir = (
            os.path.commonpath([working_dir_abs, file_path]) == working_dir_abs
        )

        if not valid_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # if file_path is not pointing to a valid file
        if not os.path.isfile(file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(file_path, "r") as f:
            contents = f.read(MAX_CHARS)

            # After reading the first MAX_CHARS...
            if f.read(1):
                contents += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )

        return contents

    except Exception as e:
        return f"Error: {str(e)}"


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": f"Get the content of a file, up to a maximum of {MAX_CHARS} characters.",
        "parameters": {
            "type": "object",
            "required": ["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory.",
                },
            },
        },
    },
}
