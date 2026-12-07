#!/usr/bin/env python3
"""Report review evidence and fail only on old unmerged branches."""
from datetime import datetime, timezone
from urllib.parse import quote
from urllib.request import Request, urlopen
import json
import os
import sys

repo = os.environ.get("GITHUB_REPOSITORY")
token = os.environ.get("GITHUB_TOKEN")
main = os.environ.get("MAIN_BRANCH", "main")
threshold = int(os.environ.get("STALE_BRANCH_DAYS", "14"))
issue_number = os.environ.get("AGENT_BOARD_ISSUE", "1")
if not repo or not token:
    raise SystemExit("GITHUB_REPOSITORY and GITHUB_TOKEN are required")

headers = {"Accept": "application/vnd.github+json", "Authorization": f"Bearer {token}", "X-GitHub-Api-Version": "2022-11-28"}

def get(path):
    request = Request(f"https://api.github.com/{path}", headers=headers)
    with urlopen(request) as response:
        return json.load(response)

branches = get(f"repos/{repo}/branches?per_page=100")
comments = get(f"repos/{repo}/issues/{issue_number}/comments?state=all&per_page=100")
now = datetime.now(timezone.utc)
stale = []
unlogged = []
for branch in branches:
    name = branch["name"]
    if name == main:
        continue
    encoded = quote(name, safe="")
    detail = get(f"repos/{repo}/branches/{encoded}")
    commit = detail["commit"]
    date = commit["commit"]["author"]["date"]
    committed = datetime.fromisoformat(date.replace("Z", "+00:00"))
    age = (now - committed).days
    owner = repo.split("/", 1)[0]
    prs = get(f"repos/{repo}/pulls?state=open&head={quote(owner + ':' + name, safe='')}&per_page=100")
    comparison = get(f"repos/{repo}/compare/{quote(main, safe='')}...{encoded}")
    files = comparison.get("files", [])
    changed = ",".join(file["filename"] for file in files[:20]) or "(no changed files returned)"
    if len(files) > 20:
        changed += f", ... +{len(files) - 20} more"
    pr_text = ",".join(f"#{pr['number']} {pr['html_url']}" for pr in prs) or "none"
    message = commit["commit"]["message"].splitlines()[0]
    branch_comments = [comment["body"] for comment in comments if f"branch={name}" in comment["body"]]
    required = ("branch=", "purpose=", "commit=", "authorised_scope=", "changed_files=", "open_pr=", "next_action=")
    evidence = next((body for body in branch_comments if all(marker in body for marker in required)), None)
    print(f"BRANCH name={name}")
    print(f"  commit={commit['sha']} url={commit['html_url']}")
    print(f"  last_commit_utc={date} age_days={age} message={message}")
    print(f"  divergence_ahead={comparison.get('ahead_by', 'unknown')} behind={comparison.get('behind_by', 'unknown')} open_prs={pr_text}")
    print(f"  changed_files={changed}")
    print(f"  issue_{issue_number}_evidence={'present' if evidence else 'missing'}")
    if not evidence:
        unlogged.append(name)
    if age > threshold and not prs:
        stale.append((name, age))

if stale:
    for name, age in stale:
        print(f"STALE_UNMERGED_BRANCH branch={name} age_days={age} threshold_days={threshold}")
    sys.exit(1)
if unlogged:
    for name in unlogged:
        print(f"UNLOGGED_BRANCH branch={name} issue={issue_number} required_fields=branch,purpose,commit,authorised_scope,changed_files,open_pr,next_action")
    sys.exit(1)
print(f"branch hygiene passed: no unmerged branch older than {threshold} days without an open pull request")
