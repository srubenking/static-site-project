from textnode import TextNode, TextType
import re

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    
    for node in old_nodes:
        if type(node) != TextNode:
            raise Exception(f"node type is {type(node)} - type should be TextNode")
        if node.text_type != TextType.TEXT or len(node.text.split(delimiter)) == 1:
            new_nodes.append(node)
        else:
            # split once on the delimiter
            # then split the second item on it again
            # if it has nothing to split on then that means it's missing a closer
            # do this in pairs until there are none left
            can_split = True
            text_to_split = node.text
            while can_split == True:
                split1 = text_to_split.split(delimiter, maxsplit=1)
                # "some **bold** text" -> ["some ", "bold** text"]
                split2 = split1[1].split(delimiter, maxsplit=1)
                # -> ["bold", " text"]
                if len(split2) == 1:
                    raise Exception("invalid markdown syntax, closing delimiter not found")
                else:
                    # create node for split1[0] with TextType.TEXT and add to new_nodes
                    new_nodes.append(TextNode(split1[0], TextType.TEXT))
                    # create node for split2[0] with text_type and add to new_nodes
                    new_nodes.append(TextNode(split2[0], text_type))
                    pass
                    # check if split2[1] can be split again
                    if len(split2[1].split(delimiter)) > 1:
                        text_to_split = split2[1]
                    else:
                        # create node for split2[1] with TextType.TEXT and add to new_nodes
                        new_nodes.append(TextNode(split2[1], TextType.TEXT))
                        can_split = False
    
    return new_nodes

def split_nodes_image(old_nodes):
    new_nodes = []
    
    for node in old_nodes:
        if type(node) != TextNode:
            raise Exception(f"node type is {type(node)} - type should be TextNode")
        if node.text_type != TextType.TEXT or extract_markdown_images(node.text) == []:
            new_nodes.append(node)
        else:
            image_links = extract_markdown_images(node.text)

            node_to_split = node.text
            for link_pair in image_links:
                image_alt = link_pair[0]
                image_link = link_pair[1]
                split = node_to_split.split(f"![{image_alt}]({image_link})", maxsplit=1)

                if len(split) > 1:
                    split_node = TextNode(split[0], TextType.TEXT)
                    image_node = TextNode(image_alt, TextType.IMAGE, image_link)
                    new_nodes.extend([split_node, image_node])
                    node_to_split = split[1]

                if split[1] != "" and extract_markdown_images(split[1]) == []:
                    new_nodes.append(TextNode(split[1], TextType.TEXT))
    
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    
    for node in old_nodes:
        if type(node) != TextNode:
            raise Exception(f"node type is {type(node)} - type should be TextNode")
        if node.text_type != TextType.TEXT or extract_markdown_links(node.text) == []:
            new_nodes.append(node)
        else:
            links = extract_markdown_links(node.text)

            node_to_split = node.text
            for link_pair in links:
                link_text = link_pair[0]
                link_url = link_pair[1]
                split = node_to_split.split(f"[{link_text}]({link_url})", maxsplit=1)

                if len(split) > 1:
                    split_node = TextNode(split[0], TextType.TEXT)
                    link_node = TextNode(link_text, TextType.LINK, link_url)
                    new_nodes.extend([split_node, link_node])
                    node_to_split = split[1]

                if split[1] != "" and extract_markdown_links(split[1]) == []:
                    new_nodes.append(TextNode(split[1], TextType.TEXT))
    
    return new_nodes

def extract_markdown_images(text):
    # take raw markdown text, return list of tuples
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

    return matches

def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

    return matches

def text_to_textnodes(text):
    nodes_list = split_nodes_link([TextNode(text, TextType.TEXT)])
    nodes_list = split_nodes_image(nodes_list)
    text_types = {
        "**": TextType.BOLD,
        "_": TextType.ITALIC,
        "`": TextType.CODE,
    }
    for delimiter in text_types:
        nodes_list = split_nodes_delimiter(nodes_list, delimiter, text_types[delimiter])
    
    return nodes_list

def markdown_to_blocks(markdown):
    # takes a raw markdown string (full document) as input, returns a list of "blocks"
    blocks = markdown.split("\n\n")
    new_blocks = []
    for block in blocks:
        if block != "":
            new_blocks.append(block.strip())

    return new_blocks