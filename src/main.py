from textnode import TextType, TextNode, text_node_to_html_node
from htmlnode import HTMLNode, LeafNode, ParentNode
from inline_markdown import split_nodes_image

def main():
    test = TextNode("This is some anchor text", "link", "https://www.boot.dev")
    print(test)
    images_node1 = TextNode(
            "Some text and ![an image](http://image.url) and ![another image](http://wow.com) and maybe ![yet another image](http://cool.beans).",
            TextType.TEXT,
            )
    split = split_nodes_image([images_node1])
    for item in split:
        print(item)

if __name__ == "__main__":
    main()