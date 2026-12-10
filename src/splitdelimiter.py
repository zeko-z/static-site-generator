from textnode import *
from htmlnode import *
import re
from extract import *

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    if delimiter != "**" and delimiter != "_" and delimiter != "`":
        raise Exception("Not a valid delimiter. Valid delimiters are: '**'(bold), '_'(italic), and '`'(code).")

    new_nodes = []

    for node in old_nodes:
        if node.text == "":
            continue

        if node.text.count(delimiter) % 2 != 0:
            raise ValueError("Invalid Markdown syntax: unmatched delimiter.")

        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        else:
            new_text = node.text.split(delimiter)
            
            for i, text in enumerate(new_text):
                if i % 2 ==  0:
                    new_nodes.append(TextNode(text, TextType.TEXT))
                else:
                    new_nodes.append(TextNode(text, text_type))

    return new_nodes

#Takes an input of a list of TextNodes and outputs a list of TextNodes with images and links in their own separate Nodes
def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:

    new_nodes = []
    
    for old_node in old_nodes:
        
        if old_node.text_type != TextType.TEXT: #Def don't want to mess with Nodes that are gtg
            new_nodes.append(old_node)
            continue

        extracted = extract_markdown_images(old_node.text)
        
        if extracted == []: #Again, gtg
            new_nodes.append(old_node)
            continue
        
        parse_text = old_node.text

        for extract in extracted:
            sections = parse_text.split(f"![{extract[0]}]({extract[1]})", 1)
            if sections[0] != '':
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(extract[0], TextType.IMAGE, extract[1]))
            parse_text = sections[1]
        
        if parse_text != '':
            new_nodes.append(TextNode(parse_text, TextType.TEXT))

    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:

    new_nodes = []
    
    for old_node in old_nodes:
        
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        extracted = extract_markdown_links(old_node.text)
        
        if extracted == []:
            new_nodes.append(old_node)
            continue
        
        parse_text = old_node.text

        for extract in extracted:
            sections = parse_text.split(f"[{extract[0]}]({extract[1]})", 1)
            if sections[0] != '':
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(extract[0], TextType.LINK, extract[1]))
            parse_text = sections[1]
        
        if parse_text != '':
            new_nodes.append(TextNode(parse_text, TextType.TEXT))

    return new_nodes

def text_to_textnodes(text):
    textnode = TextNode(text, TextType.TEXT)
    bold = split_nodes_delimiter([textnode], "**", TextType.BOLD)
    italics = split_nodes_delimiter(bold, "_", TextType.ITALIC)
    code = split_nodes_delimiter(italics, "`", TextType.CODE)
    images = split_nodes_image(code)
    links = split_nodes_link(images)
    return links

