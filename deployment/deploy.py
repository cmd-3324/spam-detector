# deploy.py
from pyinfra.operations import apt, git, pip

apt.packages(
    packages=["git", "python3-venv", "python3-pip"],
    update=True,
    _sudo=True,
)

git.repo(
    src="https://github.com/your-org/your-app.git",
    dest="/opt/app",
    branch="main",
    _sudo=True,
)

pip.packages(
    requirements="/opt/app/requirements.txt",
    virtualenv="/opt/app/.venv",
    _sudo=True,
)