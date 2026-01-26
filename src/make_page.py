from markdown_conversion import markdown_to_html_node, extract_title
from write import copy_files
import os

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    valid_dest = os.path.isdir(os.path.dirname(dest_path))
    valid_source = os.path.isfile(from_path)
    valid_template = os.path.isfile(template_path)

    if not valid_dest:
        os.makedirs(os.path.abspath(os.path.dirname(dest_path)))
    if not valid_source:
        raise Exception(f"Error: Invalid source file - {from_path}")
    if not valid_template:
        raise Exception(f"Error: Invalid template path - {template_path}")
    
    with open(from_path) as f:
        markdown = f.read()
    with open(template_path) as f:
        template = f.read()

    html_node = markdown_to_html_node(markdown)
    html = html_node.to_html()
    title = extract_title(markdown)

    result = template.replace("{{ Title }}", title)
    result = result.replace("{{ Content }}", html)
    result = result.replace('href="/', f'href="{basepath}')
    result = result.replace('src="/', f'src="{basepath}')

    with open(dest_path, "w") as f:
        f.write(result)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    valid_dir = os.path.isdir(dir_path_content)

    if not valid_dir:
        raise Exception(f"Error: Content dir {dir_path_content} is invalid")
    
    current_path = os.path.abspath(dir_path_content)
    list_dir = os.listdir(current_path)

    for item in list_dir:
        item_path = os.path.normpath(os.path.join(current_path, item))
        item_dest = os.path.normpath(os.path.join(dest_dir_path, item))
        if os.path.isdir(item_path):
            os.mkdir(item_dest)
            # recursively go deeper here
            generate_pages_recursive(item_path, template_path, item_dest, basepath)
        elif os.path.isfile(item_path):
            item_dest = os.path.normpath(os.path.join(os.path.dirname(item_dest), "index.html"))
            generate_page(item_path, template_path, item_dest, basepath)