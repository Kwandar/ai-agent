import os
import google.genai.types as types

def get_files_info(working_directory, directory="."):
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_directory, directory))
        valid_target_dir = os.path.commonpath([abs_working_directory, target_dir]) == abs_working_directory
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{target_dir}" is not a directory'

        
        "Iterate over the files in the target directory and gather their information"
        file_info_list = []
        for filename in os.listdir(target_dir):
            file_path = os.path.join(target_dir, filename)
            file_info_list.append({
                "name": filename,
                "file_size": os.path.getsize(file_path),
                "is_dir": os.path.isdir(file_path)
            })
        ret_string = ""
        for file_info in file_info_list:
            ret_string += f'- {file_info["name"]}: file_size={file_info["file_size"]} bytes, is_dir={file_info["is_dir"]}\n'
        return ret_string
    except Exception as e:
        return f"Error: {str(e)}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)