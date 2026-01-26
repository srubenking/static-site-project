import regex as re
from htmlnode import *
from textnode import *
from markdown_blocks import *
from inline_markdown import *

def markdown_to_html_node(markdown):
    block_list = markdown_to_blocks(markdown)
    root_parent = ParentNode(tag="div", children=[])
    for block in block_list:
        root_parent.children.append(block_to_html_node(block))
    return root_parent

def extract_title(markdown):
    pattern = re.compile(r"(?<=# ).*")
    headers = pattern.findall(markdown)
    if headers == []:
        raise Exception("Error: Missing h1 header for title")
    title = headers[0].strip()
    return title

def block_to_html_node(block):
    match block_to_block_type(block):
        case BlockType.HEAD:
            pattern = re.compile(r"(?<=#{1,6} ).*")
            size = len(re.findall(r"^#{1,6}", block)[0])
            tag = f"h{size}"
            text = pattern.findall(block)[0]
            if has_children(text):
                children = text_to_children(text)
                return ParentNode(tag=tag, children=children)
            else:
                return LeafNode(tag=tag, value=text)
        case BlockType.CODE:
            pattern = re.compile(r"(?<=`{3}\n)[\s\S]*(?=`{3})")
            code = LeafNode(tag="code", value=pattern.findall(block)[0])
            return ParentNode(tag="pre", children=[code])
        case BlockType.QUOTE:
            pattern = re.compile(r"(?<=>).*")
            lines = pattern.findall(block)
            # removing newlines for now to match notes from course
            text = " ".join(lines).strip()
            
            if has_children(text):
                children = text_to_children(text)
                ## bootdev doesn't like <blockquote><p></p></blockquote> format even though it's valid
                paragraph = ParentNode(tag="p", children=children)
                return ParentNode(tag="blockquote", children=[paragraph])
            else:
                paragraph = LeafNode(tag="p", value=text)
                return ParentNode(tag="blockquote", children=[paragraph])
        case BlockType.ULIST:
            pattern = re.compile(r"(?<=- ).*")
            lines = pattern.findall(block)
            list_items = []
            for line in lines:
                if has_children(line):
                    children = text_to_children(line)
                    list_items.append(ParentNode(tag="li", children=children))
                else:
                    list_items.append(LeafNode(tag="li", value=line))
            return ParentNode(tag="ul", children=list_items)
        case BlockType.OLIST:
            pattern = re.compile(r"(?<=\d\. ).*")
            lines = pattern.findall(block)
            list_items = []
            for line in lines:
                if has_children(line):
                    children = text_to_children(line)
                    list_items.append(ParentNode(tag="li", children=children))
                else:
                    list_items.append(LeafNode(tag="li", value=line))
            return ParentNode(tag="ol", children=list_items)
        case BlockType.PARA:
            lines = block.split("\n")
            text = " ".join(lines)
            if has_children(text):
                children = text_to_children(text)
                return ParentNode(tag="p", children=children)
            else:
                return LeafNode(tag="p", value=text)
        case _:
            raise Exception(f"unexpected block type {block_to_block_type(block)}")

def has_children(text):
    return len(text_to_textnodes(text)) > 1

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    html_nodes = []
    for node in text_nodes:
        html_nodes.append(text_node_to_html_node(node))
    return html_nodes