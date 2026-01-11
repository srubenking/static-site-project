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

def extract_markdown_images(text):
    # take raw markdown text, return list of tuples
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

    return matches

def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

    return matches