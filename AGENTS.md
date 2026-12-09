# Setties Repo

Dotfiles, dependencies, and global instruction files for this machine are managed in `~/setties` (`echoja/setties`).

- Global instruction files share `.codex/AGENTS.md` (`.claude/CLAUDE.md` and `.gemini/GEMINI.md` symlink to it).
- Symlinked dotfiles and global instruction files are registered in `scripts/links.json`.
- Dependencies are tracked in `scripts/deps.json`.

## Saving Changes

1. Fetch the remote and pull before editing. A pre-commit hook blocks commits when the branch is behind or cannot fetch.
2. Edit or add files in `~/setties`, and update `scripts/links.json` or `scripts/deps.json` as needed.
3. Run `cd ~/setties && ./v` to verify links, dependencies, and checks.
4. Commit and push with `cd ~/setties && git add -A && git commit -m "<message>" && git push`.
