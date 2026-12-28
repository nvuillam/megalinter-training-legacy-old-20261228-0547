"""Compute how long each pull request waited for its first review."""

import datetime
import json
import os
import subprocess
import sys

DEBUG = True


def load(path):
    """Read the exported pull requests."""
    with open(path, encoding="utf-8") as source:
        return json.load(source)


def hours_between(a, b):
    """Return the number of hours from a to b."""
    return (b - a).total_seconds() / 3600


def compute(pulls):
    """Return the average waiting time of each repository, in hours."""
    result = {}
    for p in pulls:
        if p["first_review"] is None:
            continue
        created = datetime.datetime.strptime(p["created"], "%Y-%m-%dT%H:%M:%SZ")
        reviewed = datetime.datetime.strptime(p["first_review"], "%Y-%m-%dT%H:%M:%SZ")
        result.setdefault(p["repo"], []).append(hours_between(created, reviewed))
    return {repo: sum(hours) / len(hours) for repo, hours in result.items()}


def export(averages, target):
    """Write the averages in the target folder."""
    subprocess.call("mkdir -p " + target, shell=True)
    with open(os.path.join(target, "averages.json"), "w", encoding="utf-8") as out:
        out.write(json.dumps(averages))


def main():
    """Compute the averages of the file given first, into the folder given second."""
    try:
        pulls = load(sys.argv[1])
    except (IndexError, OSError, ValueError):
        print("cannot read pulls")
        return 1
    averages = compute(pulls)
    export(averages, sys.argv[2])
    if DEBUG:
        print(averages)
    return 0


if __name__ == "__main__":
    sys.exit(main())
