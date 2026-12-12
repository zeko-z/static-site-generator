import re
from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    ULIST = "unordered_list"
    OLIST = "ordered_list"

def block_to_block_type(text:str) -> BlockType:
    if re.match(r"#{1,6} ", text):
        return BlockType.HEADING
    if text.startswith('```') and text.endswith('```'):
        return BlockType.CODE
    if text.startswith('>'):
        checks = text.split("\n")
        counter = 0
        for check in checks:
            if check.startswith('>'):
                counter += 1
        if counter == len(checks):
            return BlockType.QUOTE
    if text.startswith("- "):
        checks = text.split("\n")
        counter = 0
        for check in checks:
            if check.startswith("- "):
                counter += 1
        if counter == len(checks):
            return BlockType.ULIST
    if text.startswith("1. "):
        checks = text.split("\n")
        counter = 0
        for check in checks:
            if check.startswith(f"{counter + 1}. "):
                counter += 1
                continue
            else:
                break
        if counter == len(checks):
            return BlockType.OLIST
    return BlockType.PARAGRAPH


def markdown_to_blocks(text: str) -> list[str]:
    res = []
    splitted = text.split("\n\n")
    for i, item in enumerate(splitted):
         splitted[i] = item.strip()
         splitted[i] = splitted[i].strip("\n")
         if splitted[i] != "":
             res.append(splitted[i])
    return res

