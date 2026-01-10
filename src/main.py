from textnode import TextType, TextNode, text_node_to_html_node
from htmlnode import HTMLNode, LeafNode, ParentNode

def main():
    test = TextNode("This is some anchor text", "link", "https://www.boot.dev")
    print(test)

if __name__ == "__main__":
    main()