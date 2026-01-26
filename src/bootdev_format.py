import os

def remove_blockquote_p(file):
    with open(file) as f:
        contents = f.read()
    
    new_contents = contents.replace("<blockquote><p>", "<blockquote>")
    new_contents = new_contents.replace("</p></blockquote>", "</blockquote>")

    with open(file, "w") as f:
        f.write(new_contents)

def recursive_bootdev_format(dir="public"):
    current_path = os.path.abspath(dir)
    valid_dir = os.path.isdir(current_path)

    if not valid_dir:
        raise Exception(f"Error: Target directory {current_path} is not valid")

    list_dir = os.listdir(current_path)

    for item in list_dir:
        item_path = os.path.normpath(os.path.join(current_path, item))
        if os.path.isdir(item_path):
            recursive_bootdev_format(item_path)
        elif os.path.isfile(item_path) and item_path[-5:] == ".html":
            remove_blockquote_p(item_path)