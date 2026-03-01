from github import Github
from .config import GITHUB_TOKEN

gh = Github(login_or_token=GITHUB_TOKEN)
