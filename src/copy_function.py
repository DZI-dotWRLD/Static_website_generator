import os
import shutil



"""
write a function to copy dir and files
from static to public
"""

'''
che if exists
if does go check if it contains directory if yes
go to eat and do it again
if no directories on level delete evrething there

'''

def set_up(source_path,destination_path):
    if os.path.exists(source_path):
        if os.path.exists(destination_path):
            shutil.rmtree(destination_path)

        os.mkdir(destination_path)
        copy(source_path,destination_path)
    else:
        raise Exception("Error")


def copy(source_path,destination_path):
    src_content = os.listdir(path=source_path)

    for content in src_content:
        content_path = os.path.join(source_path, content)
        if os.path.isfile(content_path):
            des_path = shutil.copy(content_path, destination_path)
            print(des_path)
        else:
            des_dir = os.path.join(destination_path, content)
            os.mkdir(des_dir)
            copy(content_path, des_dir)
