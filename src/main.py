from textnode import TextType, TextNode, text_node_to_html_node
from htmlnode import HTMLNode, LeafNode, ParentNode
from inline_markdown import split_nodes_image
from markdown_conversion import markdown_to_html_node, extract_title
from make_page import generate_page
from write import copy_files

def main():
    copy_files()
    generate_page("content/index.md", "template.html", "public/index.html")

if __name__ == "__main__":
    main()