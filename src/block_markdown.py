from enum import Enum
from htmlnode import HTMLNode, LeafNode, ParentNode
from inline_markdown import text_to_textnodes
from textnode import TextType, TextNode, text_node_to_html_node

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(markdown: str) -> BlockType:
    lines = markdown.split("\n")
    if markdown.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if markdown.startswith("```\n") and markdown.endswith("```") and len(markdown) > 6:
        return BlockType.CODE
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST
    if all(line.startswith(f"{i}. ") for i, line in enumerate(lines, start=1)):
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    refined_blocks = []
    for block in blocks:
        if block.strip() == "":
            continue
        refined_blocks.append(block.strip())
    return refined_blocks

def text_to_children(block):
    text_nodes = text_to_textnodes(block)
    children = []
    for text_node in text_nodes:
        children.append(text_node_to_html_node(text_node))
    return children

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    block_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.HEADING:
            if block.startswith("# "):
                node = ParentNode("h1", text_to_children(block[2:]),)
            if block.startswith("## "):
                 node = ParentNode("h2", text_to_children(block[3:]))
            if block.startswith("### "):
                 node = ParentNode("h3", text_to_children(block[4:]))
            if block.startswith("#### "):
                 node = ParentNode("h4", text_to_children(block[5:]))
            if block.startswith("##### "):
                 node = ParentNode("h5", text_to_children(block[6:]))
            if block.startswith("###### "):
                 node = ParentNode("h6", text_to_children(block[7:]))
            block_nodes.append(node)
        if block_type == BlockType.PARAGRAPH:
            node = ParentNode("p", text_to_children(block.replace("\n", " ")))
            block_nodes.append(node)
        if block_type == BlockType.QUOTE:
            strings = []
            for line in block.splitlines():
                if line.startswith("> "):
                    strings.append(line[2:])
                elif line.startswith(">"):
                    strings.append(line[1:])
            string = " ".join(strings)
            node = ParentNode("blockquote", text_to_children(string))
            block_nodes.append(node)
        if block_type == BlockType.UNORDERED_LIST:
            children = []
            for line in block.splitlines():
                child_node = ParentNode("li", text_to_children(line[2:]))
                children.append(child_node)
            node = ParentNode("ul", children)
            block_nodes.append(node)
        if block_type == BlockType.ORDERED_LIST:
            children = []
            for line in block.splitlines():
                split_line = line.split(" ", 1)
                child_node = ParentNode("li", text_to_children(split_line[1]))
                children.append(child_node)
            node = ParentNode("ol", children)
            block_nodes.append(node)
        if block_type == BlockType.CODE:
            children = []
            code = ""
            for line in block.splitlines(keepends=True)[1:-1]:
                code += line
            child = text_node_to_html_node(TextNode(code, TextType.TEXT))
            children.append(child)
            node = [ParentNode("code", children)]
            outer_node = ParentNode("pre", node)
            block_nodes.append(outer_node)
    return ParentNode("div", block_nodes)
