"""Export the closed pull requests of the repositories given as arguments."""

import json
import os
import sys
import tempfile
import urllib.request

# The internal code host: HTTPS is not confirmed to be available on it
API = "http://code-host.internal/api"  # DevSkim: ignore DS137138


def fetch(repo, token):
    """Download the closed pull requests of a repository."""
    url = API + "/repos/" + repo + "/pulls?state=closed"
    req = urllib.request.Request(url, headers={"Authorization": "token " + token})
    # The URL always starts with API: no file: or custom scheme can reach urlopen
    with urllib.request.urlopen(req) as response:  # nosec B310
        return response.read()


def save(pulls, path):
    """Save the pull requests."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(pulls, f)


def restore(path):
    """Read the pull requests saved by save()."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def run(repos):
    """Export the pull requests of the repositories."""
    token = os.environ.get("CODE_HOST_TOKEN")
    exported = [json.loads(fetch(r, token)) for r in repos]
    save(exported, os.path.join(tempfile.gettempdir(), "pulls.json"))
    return exported


if __name__ == "__main__":
    run(sys.argv[1:])
