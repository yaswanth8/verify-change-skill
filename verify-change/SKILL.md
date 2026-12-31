---
name: verify-change
description: Check a code change by building the real app, running it and trying to break it. Use before shipping, committing or opening a PR for any change to what a program does (CLI, web app, API, library, script), and whenever someone asks to verify, try out, sanity-check or break a change, or asks "does this really work?" or "is this ready to ship?". Not for changes to docs, comments or tests alone.
---

# Verify a change

Version: 1.1.0 · Source and updates: https://github.com/yaswanth8/verify-change-skill

Tests show what the author thought of. This finds what they didn't, by using the app as a user would.

1. **Find the change.** Read the diff (uncommitted work, or the branch against its base) and say in one line what should now behave differently. If only docs, comments or tests changed, say there is nothing to run and stop.

2. **Build and start it.** Use the project's own `verify` or `run-*` skill in `.claude/skills/` if there is one, then CLAUDE.md, the README, package scripts or Makefile. Run what a user runs, not a test harness. If it doesn't build or start, stop and report the error.

3. **Check that it works.** Do the main thing the change is for, once, and look at the real output. **Web page**: use a real browser, at desktop and phone width; read the console, failed requests and a screenshot.

4. **Try to break it.** Run the cases that could hurt this change:
   - **Odd input**: empty, missing, huge, negative, wrong type, unicode, spaces and quotes
   - **Stopped halfway**: Ctrl-C, Escape, closed tab, lost connection, then start again
   - **The same thing twice**: run it again, double-click, two at once
   - **Other ways in**: every flag, mode, page or caller that reaches the changed code
   - **Turned off**: with the new flag or option off, the old behavior is unchanged
   - **Old data**: files, settings or records saved before the change

5. **New or old?** Rerun each failure on the old code (`git worktree add --detach <temp dir> <base>`, removed after), with a copy of the same data. Fails there too: it is an existing bug, not this change's.

6. **Report.** Verdict first: works, broken, or couldn't check. Then each case: the exact command or action and what you saw. For a failure: steps to reproduce, the causing line, new or existing. Name what you couldn't run and why; never list it as passing.

Use local or test data. Ask before touching production, real accounts, payments or messages to real people. Clean up what you started. Report bugs, don't fix them, unless asked. When asked: first add the failing case as a test and see it fail, then fix, then rerun it and the main case.
