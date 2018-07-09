import pyperclip
from git import Repo, refresh  # GitPython

pyperclip.copy("https://raw.githubusercontent.com/wiki/shmily326/ImageBed/")

# 新建版本库对象
repo = Repo(r'E:\Atom_Project\ImageBed')

# 获取版本库暂存区
index = repo.index
# 添加修改文件
index.add(['*'])
# 提交修改到本地仓库
index.commit('update')

# 获取远程仓库
remote = repo.remote()

# 推送本地修改到远程仓库
remote.push()

