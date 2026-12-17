import re
from enum import Enum
from htmlnode import HTMLNode, LeafNode, ParentNode
from splitnode import text_to_textnodes
from textnode import text_node_to_html_node, TextNode, TextType
import os


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"





def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    filtered_blocks = []
    for block in blocks:
        stripped = block.strip()
        if stripped != "":
            filtered_blocks.append(stripped)
    return filtered_blocks



def extract_title(markdown):
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        if block_to_block_type(block) == BlockType.HEADING:
            splited_block = block.split(" ", 1)
            header_level = len(splited_block[0])
            if header_level == 1:
                return splited_block[1].strip()


    raise Exception("No h1 section")



def block_to_block_type(block:str):
    heading_pattern = r"^[#]{1,6} .+"
    code_pattern = r"^```\n[\s\S]*?\n```$"
    quote_pattern = r"^> ?[^\n]*(?:\n> ?[^\n]*)*$"
    unordered_list_pattern = r"^- [^\n]+(?:\n- [^\n]+)*$"
    ordered_list_pattern = r"^1\. [^\n]+(?:\n\d+\. [^\n]+)*$"


    if re.match(heading_pattern, block):
        return BlockType.HEADING
    elif re.match(code_pattern, block):
        return BlockType.CODE
    elif re.match(quote_pattern, block):
        return BlockType.QUOTE
    elif re.match(unordered_list_pattern, block):
        return BlockType.UNORDERED_LIST
    elif re.match(ordered_list_pattern, block):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH




def markdown_to_html_node(markdown):

    blocks = markdown_to_blocks(markdown)
    nodes_list = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.PARAGRAPH:
            nodes_list.append(paragraph_to_html_node(block))
        elif block_type == BlockType.HEADING:
            nodes_list.append(heading_to_html_node(block))
        elif block_type == BlockType.CODE:
            nodes_list.append(code_to_html_node(block))
        elif block_type == BlockType.ORDERED_LIST:
            nodes_list.append(block_to_html_ol_node(block))
        elif block_type == BlockType.UNORDERED_LIST:
            nodes_list.append(block_to_html_ul_node(block))
        elif block_type == BlockType.QUOTE:
            nodes_list.append(block_to_quote(block))
        else:
            raise ValueError("invalid block type")




    return ParentNode(tag="div", children=nodes_list)




def text_to_children(text):

    text_nodes_list = text_to_textnodes(text)
    html_nodes_list = []
    for node in text_nodes_list:
        html_nodes_list.append(text_node_to_html_node(node))
    return html_nodes_list


def paragraph_to_html_node(block):
    splited_block = block.split("\n")
    joined_block = " ".join(splited_block)
    child_nodes = text_to_children(joined_block)
    return ParentNode(tag="p", children=child_nodes)



def heading_to_html_node(block):
    splited_block = block.split(" ", 1)
    header_level = len(splited_block[0])
    child_nodes = text_to_children(splited_block[1])
    return ParentNode(tag=f"h{header_level}", children=child_nodes)



def code_to_html_node(block):
    text_inside = block[4:-3]
    text_node = TextNode(text_inside, TextType.CODE)
    html_node =  text_node_to_html_node(text_node)
    return ParentNode(tag="pre", children=[html_node])


"""
1. Item1
2. Item2
3. Item3
4. Item4

<li>Item1</li><li>Item2</>....

"""
def block_to_html_ol_node(block):
    splited_block = block.split("\n")
    only_items_list = []
    for item in splited_block:
        if item != "":
            item_splited = item.split(". ", 1)
            only_items_list.append(item_splited[1])
    items_nodes = []
    for item in only_items_list:
        children = text_to_children(item)
        items_nodes.append(ParentNode("li", children))
    return ParentNode("ol", items_nodes)



def block_to_html_ul_node(block):
    splited_block = block.split("\n")
    only_items_list = []
    for item in splited_block:
        if item != "":
            item_splited = item.split("- ", 1)
            only_items_list.append(item_splited[1])
    items_nodes = []
    for item in only_items_list:
        children = text_to_children(item)
        items_nodes.append(ParentNode("li", children))
    return ParentNode("ul", items_nodes)



def block_to_quote(block):
    splited_block = block.split("\n")
    only_items_list = []
    for item in splited_block:
        if item != "":
            item_splited = item.split(">", 1)
            only_items_list.append(item_splited[1].lstrip())
    joined_items = " ".join(only_items_list)
    children = text_to_children(joined_items)

    return ParentNode("blockquote", children)





def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r") as f:
        from_file_content = f.read()

    with open(template_path, "r") as f:
        template_file_content = f.read()

    html_node = markdown_to_html_node(from_file_content)
    html_string = html_node.to_html()
    title = extract_title(from_file_content)

    template_file_content = template_file_content.replace("{{ Title }}", title)
    template_file_content = template_file_content.replace("{{ Content }}", html_string)
    template_file_content = template_file_content.replace('href="/', f'href="{basepath}')
    template_file_content = template_file_content.replace('src="/', f'src="{basepath}')


    path = os.path.dirname(dest_path)

    if path != "":
        os.makedirs(path, exist_ok=True)

    with open(dest_path, "w") as f:
        f.write(template_file_content)




def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    content_list = os.listdir(dir_path_content)

    for content in content_list:
        from_path = os.path.join(dir_path_content, content)
        if os.path.isfile(from_path):
            dest_file = content.replace(".md", ".html")
            dest_path = os.path.join(dest_dir_path, dest_file)
            generate_page(from_path, template_path, dest_path,basepath)
        else:
            dir_path = os.path.join(dir_path_content, content)
            dest_path = os.path.join(dest_dir_path,content)
            generate_pages_recursive(dir_path, template_path, dest_path, basepath)
