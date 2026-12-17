import os
import sys
from textnode import TextNode, TextType
from copy_function import set_up
from markdown_blocks import generate_page, generate_pages_recursive



dir_path_static = "./static"
dir_path_public = "./docs"
dir_path_content = "./content"
template_path = "./template.html"

basepath = "/"

if len(sys.argv) > 1:
    basepath = sys.argv[1]


def main():


    set_up(dir_path_static, dir_path_public)



    generate_pages_recursive(
        dir_path_content,
        template_path,
        dir_path_public,
        basepath,
    )





main()
