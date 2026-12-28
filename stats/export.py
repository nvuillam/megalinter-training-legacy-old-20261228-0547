"""Export the closed pull requests of the repositories given as arguments."""

import os
import pickle
import sys
import urllib.request

API = "http://code-host.internal/api"


def fetch(repo, token):
    """Download the closed pull requests of a repository."""
    url = API + "/repos/" + repo + "/pulls?state=closed"
    req = urllib.request.Request(url, headers={"Authorization": "token " + token})
    with urllib.request.urlopen(req) as response:
        return response.read()


def save(pulls, path):
    """Save the pull requests."""
    with open(path, "wb") as f:
        pickle.dump(pulls, f)


def restore(path):
    """Read the pull requests saved by save()."""
    with open(path, "rb") as f:
        return pickle.load(f)


def run(repos):
    """Export the pull requests of the repositories."""
    token = os.environ.get("CODE_HOST_TOKEN")
    exported = [fetch(r, token) for r in repos]
    save(exported, "/tmp/pulls.pickle")
    return exported


if __name__ == "__main__":
    run(sys.argv[1:])
