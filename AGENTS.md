# AGENTS.md

> Instructions for AI agents (Claude, Codex, Copilot, etc.) working in this repository.

---

## Project Overview

LocalMusic is a Discord bot that plays musics and audio files like MP3 and FLAC from a local library provided by the admin. When the container is ran, the admin will provide a directory (Like `/mnt/media/musics`), and the bot will those files directly in the voice channel instead of relying on third party services.
---

## Repository Structure

```
/src
/tests
```

---

## Development Setup

```bash
# Install dependencies
pip install -r requirements.txt
# Run locally
python3 main.py
```

---

## Code Style & Conventions

- **Language/runtime:** Refer to `pyproject.toml`
- **Formatter:** Prettier, Black
- **Linter:** <!-- e.g. ESLint, Ruff --> WIP

---

## Testing (WIP)
```bash
# Run all tests
`pytest`

# Run a single test
<test command for one file>
```

- Tests live in `tests/` 
- Aim for coverage on new logic; don't break existing tests

---

## Making Changes

1. Keep PRs focused — one concern per branch
2. Write or update tests for changed code
3. Update relevant docs if behavior changes
4. Do **not** commit secrets, build artifacts, or generated files

---

## Off-Limits

<!-- List files, dirs, or actions agents should never touch. -->
- Do not run destructive commands (`DROP`, `rm -rf`, etc.) without explicit instruction
- Do not touch .env, investigation is allowed if relevant to the context, but it's read-only for agents.
- Never run arbitrary `pip upgrade` etc, already used dependencies are frozen by design unless specified.
- Writing on requirements.txt is allowed if relevant, but for features only available in updated libraries, ask for permission first.

---

## Relevant Docs

- [Nextcord Reference](https://docs.nextcord.dev/en/stable/index.html)
- [LocalMusic Repository](https://github.com/RoPedro/localmusic)
<!-- Add more as needed -->

## Pull request description framework

When asked to generate a PR description:
1. Read the changes of current branch;
2. Link commit hashes to changes description when feasible;
3. Use this formatting;
4. Try opening a PR using Github CLI, if it doesn't exist/Not authenticated/Other errors, skip gracefully and tell the user why it skipped;
5. *Never* try merging anything, only open.

## Features:
- Lorem ipsum. <commit hash>
- sit amet. <commit hash>

## Fix:
- consectur adpiscing. <commit hash>
- elit, sed. <commit hash>

## Chore:
- Version bump x.y.z <commit hash>
- README.md reflects K <commit hash>