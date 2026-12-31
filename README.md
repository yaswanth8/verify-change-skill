# Verify change: a Claude skill that tries to break your code before you ship it

Version 1.1.0 · [Changelog](CHANGELOG.md) · [Download](https://github.com/yaswanth8/verify-change-skill/raw/main/dist/verify-change.zip)

Passing tests show that the code does what its author thought of. This skill has Claude build your app, run it like a user would, and look for what the tests missed.

```
/verify-change
I added a --tag flag, tests pass. Is it ready to ship?
try to break my last commit
```

## What it does

1. Reads the diff to see what should behave differently.
2. Builds and starts the real app. If that fails, it stops and gives you the error.
3. Tries the main thing once, then tries to break it: odd or huge input, stopping halfway, doing the same thing twice, every flag and way in, the option turned off, and data saved by the old version.
4. Reruns each failure on your code from before the change, so you know which bugs are yours and which were already there.
5. Reports what it ran and what it showed, with steps to reproduce each failure and a list of what it couldn't check.

Web pages are checked in a real browser, at desktop and phone width, including the console.

It works with any project that Claude can run: a CLI, web app, API, library or script. It reports bugs and leaves your code alone unless you ask for fixes. It uses local or test data, and asks before touching production, real accounts or payments.

## Install

- **Claude Code, all your projects**: copy the `verify-change/` folder into `~/.claude/skills/`.
- **Claude Code, one project**: copy it into that project's `.claude/skills/` and commit it.
- **Claude.ai**: upload [`dist/verify-change.zip`](dist/verify-change.zip) in **Customize → Skills**, with code execution turned on. Claude can only check code you give it in the chat.

## How it relates to Claude Code's own `/verify`

Claude Code comes with a `/verify` command, and a project can save its own build steps in `.claude/skills/verify/`. This skill has a different name so that it replaces neither, and it uses a project's saved steps when it finds them.

## Develop

```
python3 -m unittest discover -s tests -v   # tests (needs git and Node)
python3 tools/build.py                      # rebuild dist/
python3 tools/build.py --check              # CI: versions agree and dist/ is current
evals/setup.sh notes-cli /tmp/notes         # set up a sample app with hidden bugs to try the skill on
```

Release: bump `verify-change/VERSION`, the Version line in SKILL.md and CHANGELOG.md, rebuild, push.

MIT License.
