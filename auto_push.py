import pyperclip
from git import Repo, refresh  # GitPython

pyperclip.copy("https://raw.githubusercontent.com/wiki/shmily326/ImageBed/")

# 新建版本库对象
repo = Repo(r'E:\Atom_Project\ImageBed')
git = repo.git
git.add('*') # git add test1.txt
git.commit('-a -m', 'update') # git commit -m 'this is a test'


# 获取远程仓库
remote = repo.remote()
# 推送本地修改到远程仓库
remote.push()

