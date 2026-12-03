from textnode import TextNode, TextType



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
