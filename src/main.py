from textnode import TextType, TextNode, text_node_to_html_node
from htmlnode import HTMLNode, LeafNode, ParentNode
from inline_markdown import split_nodes_image
from markdown_conversion import markdown_to_html_node, extract_title
from make_page import generate_page, generate_pages_recursive
from write import copy_files
from bootdev_format import recursive_bootdev_format
import sys

def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    
    copy_files(target="docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)
    recursive_bootdev_format()

if __name__ == "__main__":
    main()