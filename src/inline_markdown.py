import re
from textnode import TextType, TextNode

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        else:
            split_node = node.text.split(delimiter)
            if len(split_node) % 2 == 0:
                raise Exception("No closing delimiter found")
            for i in range(len(split_node)):
                if split_node[i] == "":
                    continue
                if i % 2 == 0:
                    new_nodes.append(TextNode(split_node[i], TextType.TEXT))
                else:
                    new_nodes.append(TextNode(split_node[i], text_type))

    return new_nodes

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        else:
            image_info = extract_markdown_images(node.text)
            remaining = node.text
            for image in image_info:
                image_alt = image[0]
                image_link = image[1]
                split_node = (remaining.split(f'![{image_alt}]({image_link})', 1))
                before = split_node[0]
                remaining = split_node[1]
                if before != "":
                    new_nodes.append(TextNode(before, TextType.TEXT))
                new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))
            if remaining != "":
                new_nodes.append(TextNode(remaining, TextType.TEXT))

    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        else:
            link_info = extract_markdown_links(node.text)
            remaining = node.text
            for link in link_info:
                link_text = link[0]
                link_url = link[1]
                split_node = (remaining.split(f'[{link_text}]({link_url})', 1))
                before = split_node[0]
                remaining = split_node[1]
                if before != "":
                    new_nodes.append(TextNode(before, TextType.TEXT))
                new_nodes.append(TextNode(link_text, TextType.LINK, link_url))
            if remaining != "":
                new_nodes.append(TextNode(remaining, TextType.TEXT))

    return new_nodes

def text_to_textnodes(text):
    old_nodes = [TextNode(text, TextType.TEXT)]
    bold = split_nodes_delimiter(old_nodes,"**", TextType.BOLD)
    italic = split_nodes_delimiter(bold,"_", TextType.ITALIC)
    code = split_nodes_delimiter(italic,"`", TextType.CODE)
    link = split_nodes_link(code)
    image = split_nodes_image(link)
    return image

def extract_markdown_images(text):
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text):
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
