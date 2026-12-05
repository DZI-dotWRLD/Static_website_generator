from textnode import TextNode, TextType
from extractmarkdown import extract_markdown_images, extract_markdown_links



def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        splitted_node = node.text.split(delimiter)

        if len(splitted_node) % 2 == 0:
            raise ValueError("invalid markdown, formatted section not closed")

        for index in range(len(splitted_node)):
            if splitted_node[index] == "":
                continue
            if index % 2 == 0:

                text_nodes = TextNode(splitted_node[index], TextType.TEXT)
                new_nodes.append(text_nodes)
            else:
                other_nodes = TextNode(splitted_node[index], text_type)
                new_nodes.append(other_nodes)
    return new_nodes




def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        content  = extract_markdown_images(node.text)
        if len(content) < 1:
            new_nodes.append(node)
            continue
        remaining_text = node.text
        for alt, link in content:
            sections = remaining_text.split(f"![{alt}]({link})", 1)
            if sections[0] != "":
                text_node = TextNode(sections[0], TextType.TEXT)
                new_nodes.append(text_node)

            image_node = TextNode(alt, TextType.IMAGE, link)
            new_nodes.append(image_node)
            remaining_text = sections[1]
        if remaining_text != "":
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))

    return new_nodes



def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        content  = extract_markdown_links(node.text)
        if len(content) < 1:
            new_nodes.append(node)
            continue
        remaining_text = node.text
        for alt, link in content:
            sections = remaining_text.split(f"[{alt}]({link})", 1)
            if sections[0] != "":
                text_node = TextNode(sections[0], TextType.TEXT)
                new_nodes.append(text_node)

            link_node = TextNode(alt, TextType.LINK, link)
            new_nodes.append(link_node)
            remaining_text = sections[1]
        if remaining_text != "":
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))

    return new_nodes






def text_to_textnodes(text):
    original_text_node = TextNode(text, TextType.TEXT)
    nodes_list = split_nodes_delimiter([original_text_node],"**", TextType.BOLD)
    nodes_list = split_nodes_delimiter(nodes_list, "_", TextType.ITALIC)
    nodes_list = split_nodes_delimiter(nodes_list, "`", TextType.CODE)
    nodes_list = split_nodes_image(nodes_list)
    nodes_list = split_nodes_link(nodes_list)

    return nodes_list
