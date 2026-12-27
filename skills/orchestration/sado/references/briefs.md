# Briefs, reports and complaints

An agent knows only its brief. Give it the goal and the reasons, then trust it with the method. Under a page; point to files for the rest.

## Brief

```text
GOAL      what works when you're done, for whom, and why it matters
START     repository, worktree, branch, what to read first
DONE      the ticket's criteria, each checkable
SKILLS    named skills to load first, or "none fits"
KNOWN     decisions made, dead ends, the person's own words where they matter
LIMITS    what not to touch, do, stop or publish; delete nothing you didn't
          make, settings included; memory, disk, one build at a time
SAVE      commit after each stage; hand back near 150k tokens of context, and
          don't end your turn while your own background work is still running
LOOK      web interface: your own headless Playwright, at these widths;
          always, also for small fixes
REPORT    the format below
```

In a pull request, write "Part of #12" unless every criterion is met. "Closes" shuts the issue with the rest undone.

Quote the person's feedback instead of summarising it: "clean it up" and "this is terrible" ask for different work.

## Report

```text
RESULT      done / partly / blocked, in one line, with branch and commit
SEEN        what you watched work, and where
TESTED      what only tests cover
UNCHECKED   what nobody has looked at
DECISIONS   choices you made, with the reason
COMPLAINTS  see below, or "none"
NEED        what only the person can decide
```

## Complaints

Ask for them plainly: "List everything that got in your way or looks wrong, even outside your ticket. You won't be marked down for it, and an unreported problem is worse than a small one."

```text
- [blocker|hurts|minor] what, where, what it costs, suggested fix
```

| Verdict | When |
| --- | --- |
| Fix now | it blocks work, risks data or privacy, or breaks something shipped |
| Ticket | real, and can wait |
| Ask | it needs the person's taste, money or permission |
| Drop | wrong or not worth it; write why |

Tell the person about anything that went wrong on their computer or in public, even if it's fixed.

## Review brief

Give a reviewer the diff, the criteria and the risks, not the builder's opinion. Ask for findings with a way to reproduce each, worst first, and accept "nothing found". Check a finding before fixing it: reviewers are wrong too.

Review bots can find something new in every fix. After the second round, fix only what risks data, access, money or a crash, list the rest as leftovers in the pull request, and stop.
