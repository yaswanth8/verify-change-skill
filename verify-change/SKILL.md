---
name: verify-change
description: Check a code change by building the real app, running it and trying to break it. Use before shipping, committing or opening a PR for any change to what a program does (CLI, web app, API, library, script), and whenever someone asks to verify, try out, sanity-check or break a change, or asks "does this really work?" or "is this ready to ship?". Not for changes to docs, comments or tests alone.
---

# Verify a change

Version: 1.0.0 · Source and updates: https://github.com/yaswanth8/verify-change-skill

Passing tests show that the code does what its author thought of. This finds what they didn't, by using the app the way a user would.

1. **Find the change.** Read the diff (uncommitted work, or the branch against its base) and say in one line what should now behave differently. If only docs, comments or tests changed, say there is nothing to run and stop.

2. **Build and start it.** Take the commands from the project: its own `verify` or `run-*` skill in `.claude/skills/` if there is one, then CLAUDE.md, the README, and the package scripts or Makefile. Run what a user would run, not a test harness. If it doesn't build or start, stop and report the error.

3. **Check that it works.** Do the main thing the change is for, once, and look at the real output.

4. **Try to break it.** Pick the cases that could plausibly hurt this change, and run them:
   - **Odd input**: empty, missing, huge, negative, wrong type, unicode, spaces and quotes
   - **Stopped halfway**: Ctrl-C, Escape, closed tab, lost connection, then start again
   - **The same thing twice**: run it again, double-click, two at once
   - **Other ways in**: every flag, mode, page or caller that reaches the changed code, including resumed sessions and piped input
   - **Turned off**: with the new flag or option off, the old behavior is unchanged
   - **Old data**: files, settings or records saved before the change

   For a large change, use a workflow or subagents, if you have them, to find more cases.

5. **Report what you ran and what it showed.** Start with the verdict: works, broken, or couldn't check. Then list each case with the exact command or action and the result you saw. For each failure, give the steps to reproduce it and the line that causes it. Name anything you couldn't run and why. Never list a case you didn't run as passing.

Use local or test data. Before a case would touch production, real accounts, payments or messages to real people, ask. Clean up the files and processes you started. Report bugs rather than fixing them, unless the user asked for fixes too; after a fix, rerun the case that failed and the main case.
