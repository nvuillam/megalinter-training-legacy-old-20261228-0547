# reviewer-stats

> **Fictional story and code.** The practice project of the free
> [MegaLinter training](https://oxsecurity.github.io/megalinter-training/), Level 3.

reviewer-stats computes, every night, how long each pull request waited for its first review.
It was written years before Patchwork and nobody wants to rewrite it. Patchwork reads its numbers.

## How it runs

1. `scripts/nightly.sh` exports the pull requests
2. `stats/compute.py` computes the waiting times
3. `reports/*.sql` fill the dashboards

* Owner: the platform team

## Check your code before you commit

A [MegaLinter](https://megalinter.io/latest/install-native/) git hook checks
your code on this machine, without Docker. You need Node.js and
[uv](https://docs.astral.sh/uv/), and Git Bash on Windows.

Each teammate runs these commands once, from the root of the repository:

```sh
npx mega-linter-runner@beta --install-linters
npx mega-linter-runner@beta --install-hooks pre-commit
npx mega-linter-runner@beta --approve-repo
```

Run the last command in an interactive terminal, and read what it shows before
you answer. It allows the hook to run the linters able to execute code of the
repository, and the plugins and commands of the configuration. It asks again
when the configuration changes. Until you approve, the hook skips those linters
and names them after `Not run:`.

- The hook checks the staged files, with the `NATIVE_LINTERS` of
  `.mega-linter.yml`: CI runs the other linters too
- The hook **fixes files** when it can, and blocks the commit when errors
  remain. Review the fixes, stage and commit them
- To remove the hook: `npx mega-linter-runner@beta --uninstall-hooks`
