import os
import subprocess
import sys

project_folder = "./demoProject0"
command_run_cmake = 'cmake -G "MinGW Makefiles" -DCMAKE_EXPORT_COMPILE_COMMANDS=ON'

#compile_commands.json, find it

def make_command():
    current_dir = os.getcwd()

    if os.path.isdir(f'{project_folder}'):
        print("Folder exists")
    else:
        print("Folder does not exist")

    #cmd =  f"{project_folder}/{command_run_cmake} -S {project_folder} -B ../{project_folder}/build"
    #cmd = f"{command_run_cmake} -S {project_folder} -B {project_folder}/build --target clean \n cmake --build build"
#     cmd = f'''
#     cd {project_folder}\n
#     {command_run_cmake} -S . -B ./build
# '''
    cmd = f"{command_run_cmake} -S {project_folder} -B {project_folder}/build"
    return cmd

def print_result(result):
    # Print captured output
    print("STDOUT:")
    print(result.stdout)

    print("STDERR:")
    print(result.stderr)

try:
    cmake_command = make_command()
    # Capture both stdout and stderr
    result = subprocess.run(
        cmake_command,
        capture_output=True,      # captures stdout and stderr
        text=True,                # returns strings instead of bytes
        check=False               # do not raise exception on non-zero exit (we'll check manually)
    )

    print_result(result)

    # Check return code
    if result.returncode == 0:
        print("CMake configured successfully.")
    else:
        print(f"CMake failed with return code {result.returncode}")
        sys.exit(result.returncode)

except FileNotFoundError:
    print("Error: 'cmake' command not found. Is CMake installed and in PATH?")
    sys.exit(1)

def main(name):
    ff = f"{project_folder}/{command_run_cmake}"
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {ff}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main('PyCharm')
