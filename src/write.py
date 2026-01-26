import os
import shutil

def copy_files(source="./static", target="./public"):
    # first delete the contents of public
    valid_source = os.path.isdir(source)

    if valid_source:
        source_path = os.path.abspath(source)
        try:
            target_path = os.path.abspath(target)
            if os.path.exists(target_path):
                shutil.rmtree(target)
            os.mkdir(target_path)
        except Exception as e:
            return f"Error: issue with target path, {e}"

        list_dir = os.listdir(source)

        for item in list_dir:
            item_path = os.path.normpath(os.path.join(source_path, item))
            if os.path.isdir(item_path):
                new_dir = os.path.normpath(os.path.join(target_path, item))
                os.mkdir(new_dir)
                copy_files(source=item_path, target=new_dir)
            elif os.path.isfile(item_path):
                shutil.copy(item_path, target_path)
    else:
        raise Exception("Error: invalid source")