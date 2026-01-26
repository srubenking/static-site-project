from enum import Enum
import regex as re

class BlockType(Enum):
    PARA = "paragraph"
    HEAD = "heading"
    CODE = "code"
    QUOTE = "quote"
    ULIST = "unordered_list"
    OLIST = "ordered_list"

def markdown_to_blocks(markdown):
    # takes a raw markdown string (full document) as input, returns a list of "blocks"
    blocks = markdown.split("\n\n")
    new_blocks = []
    for block in blocks:
        if block != "":
            new_blocks.append(block.strip())

    return new_blocks

def block_to_block_type(md_block):
    # md_block is a single block, obtained by iterating over the list produced by markdown_to_blocks(markdown)
    # use re.compile(r"pattern") to save the pattern
    # and then pattern.match(md_block) to check if it's a match
    # or one-liner: re.match(r"pattern", string) # No need to compile

    heading = re.compile(r"(#{1,6} )(.*)")
    code_block = re.compile(r"(```)([\s\S]*)\1")
    quote_block = re.compile(r"(>)(.*)")
    un_list = re.compile(r"(- )(.*)")
    or_list = re.compile(r"(\d\. )(.*)")

    if heading.match(md_block):
        if "\n" in md_block:
            raise Exception(f"misformatted header - expecting 0 new lines in block but seeing {md_block.count("\n")} instead")
        block_type = BlockType.HEAD
    elif code_block.match(md_block):
        block_type = BlockType.CODE
    elif quote_block.match(md_block):
        quote_lines = md_block.split("\n")
        for line in quote_lines:
            if not quote_block.match(line):
                raise Exception("misformatted quote block - expecting '>' at start of each line")
        block_type = BlockType.QUOTE
    elif un_list.match(md_block):
        un_list_lines = md_block.split("\n")
        for line in un_list_lines:
            if not un_list.match(line):
                raise Exception("misformatted unordered list - expecting '- ' at start of each line")
        block_type = BlockType.ULIST
    elif or_list.match(md_block):
        or_list_lines = md_block.split("\n")
        i = 1
        for line in or_list_lines:
            if not or_list.match(line):
                raise Exception(f"misformatted ordered list - expecting '[digit]. ' at start of each line, instead seeing '{line[0]}'")
            elif int(line[0]) != i:
                raise Exception(f"list order incorrect, expecting '{i}' but instead seeing '{line[0]}'")
            i += 1
        block_type = BlockType.OLIST
    else:
        block_type = BlockType.PARA

    return block_type