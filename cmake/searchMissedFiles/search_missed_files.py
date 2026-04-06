import os
import json
from typing import List
from pathlib import Path

path_to_cmake_json_output = "./project0/build/compile_commands.json"

def iter_all_by_key(obj, target_key):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == target_key:
                yield v
            yield from iter_all_by_key(v, target_key)
    elif isinstance(obj, list):
        for item in obj:
            yield from iter_all_by_key(item, target_key)

def is_path_forbidden(file_path, forbidden_folders):
    path = Path(file_path)
    # Get all parent directory names (excluding the file itself)
    parent_parts = path.parent.parts  # e.g., ('home', 'user', 'temp')
    return any(part in forbidden_folders for part in parent_parts)

def get_all_files(
        path,
        exclude_by_file_name: List,
        exclude_by_extension: List,
        exclude_by_begin_file_name: List,
        exclude_by_sub_folder: List):
    file_names = set(exclude_by_file_name)
    extentions = set(exclude_by_extension)
    begins_with = set(exclude_by_begin_file_name)
    sub_folders = set(exclude_by_sub_folder)
    all_files = []
    for root, dirs, files in os.walk(path):
        for file in files:
            full_path = os.path.join(root, file)
            file_name = Path(full_path).name
            if file_name in file_names:
                continue
            ext = Path(file_name).suffix
            if ext in extentions:
                continue
            filename_lower = file_name.lower()
            forbidden_lower = {p.lower() for p in begins_with}
            if filename_lower.startswith(tuple(forbidden_lower)):
                continue
            check_sub_folder = is_path_forbidden(full_path, sub_folders)
            if check_sub_folder:
                continue

            all_files.append(full_path)
    return all_files

def main(name):
    path = path_to_cmake_json_output
    current_dir = os.getcwd()
    print(f'path={path}, dir={current_dir}')

    path2 = './demoProject0/build/compile_commands.json'
    base_folder = './demoProject0'

    with open(path2, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Use it
    print('Compiled files:')
    all_compiled0 = []
    for val in iter_all_by_key(data, 'file'):
        all_compiled0.append(val)
        print(val)

    all_compiled = set(all_compiled0)

    print('Found files:')
    all = get_all_files(base_folder,
                        ['.gitignore'],
                        ['.py'],
                        ['CMakeLists.txt'],
                        ['build'])

    all_files = set(all)
    for val in all:
         print(val)

    # find files from all_files which are NOT in all_compiled
    diff = all_files - all_compiled

    if len(diff)==0:
        print('!All important files been compiled and no one missed in CMakeLists')
    else:
        print('!Found files that is NOT compiled, i.e. most likely missed in CMakeLists:')
        for val in diff:
            file_path = Path(val)
            path_base_folder = Path(base_folder)

            rel_path = file_path.relative_to(path_base_folder)
            print(rel_path)


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main('PyCharm')
