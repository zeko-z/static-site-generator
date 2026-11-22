from textnode import *
from htmlnode import *
import re

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    if delimiter != "**" and delimiter != "_" and delimiter != "`":
        raise Exception("Not a valid delimiter. Valid delimiters are: '**'(bold), '_'(italic), and '`'(code).")

    new_nodes = []

    for node in old_nodes:
        if node.text.count(delimiter) % 2 != 0:
            raise ValueError("Invalid Markdown syntax: unmatched delimiter.")

        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        else:
            new_text = re.split(f"({delimiter})", node.text)
            
            inside_delimiter = False

            for text in new_text:
                if text == delimiter:
                    inside_delimiter = not inside_delimiter
                    continue

                if inside_delimiter:
                    new_nodes.append(TextNode(text, text_type))
                else:
                    new_nodes.append(TextNode(text, TextType.TEXT))

    return new_nodes
