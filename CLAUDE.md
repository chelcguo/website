# Instructions for Claude Code

The owner is not a programmer and edits this site by asking Claude Code in plain English.

- Keep all user-facing text in `content.yaml`. Don't hard-code copy in templates.
- Preserve the existing design unless the owner explicitly asks for a design change. Don't add sections, decoration, animation or features that weren't requested.
- Never invent credentials, results, testimonials or statistics. Use only facts the owner provides.
- Run `python3 build.py` after changes to check the site still builds.
- After a change, give a one-line plain-English summary of what changed. Commit and push to `main` only when the owner asks; pushing publishes the site.
