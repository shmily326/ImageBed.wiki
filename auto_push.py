import pyperclip
from git import Repo, refresh  # GitPython
import os

PATH = r'E:\Atom_Project\ImageBed'
pyperclip.copy("https://raw.githubusercontent.com/wiki/shmily326/ImageBed/")

def find_new(dirname):
    name_list = []
    postfix = ['jpg','png','gif','bmp','jpeg']
    for maindir, subdir, file_name_list in os.walk(dirname):
        for name in file_name_list:
            if name.split('.')[-1] in postfix:
                name_list.append(name)
    return name_list

def push():
    # 新建版本库对象
    repo = Repo(PATH)
    git = repo.git
    for file in find_new(PATH):
        print(file)
        git.add('.') # git add exist
    git.commit('-m', 'update')

    # 获取远程仓库
    remote = repo.remote()
    # 推送本地修改到远程仓库
    remote.push()

push()

