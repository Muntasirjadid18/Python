import os

# specify the directory name
path = "/Web development"

def print_directory_contents(path):
    try:
        entries = os.listdir(path)
        print(f"Contents of directory '{path}':")
        for name in entries:
            print(name)
    except FileNotFoundError:
        print(f"Error: The directory '{path}' does not exist.")
    except NotADirectoryError:
        print(f"Error: The path '{path}' is not a directory.")
    except PermissionError:
        print(f"Error: Permission denied to access '{path}'.")

print_directory_contents(path)
