# Planning

Two ways in. **Tickets** when you can already say what to build. **A map** when you can't, and deciding is the work. If a map has nothing undecided left on it, you only needed tickets.

The ideas here come from Matt Pocock's [`to-tickets` and `wayfinder`](https://github.com/mattpocock/skills) (MIT). When the person has those and types them, follow the originals.

## Tickets

1. **Read** the request, the code and past decisions. Use the project's own words.
2. **Make room first.** If a small clean-up would make the change easy, it's the first ticket.
3. **Slice thin and whole.** Each ticket goes through every layer it touches, works on its own, can be shown, and fits one fresh agent. "All the database work" isn't a slice; "a person can save one note" is.
4. **Say what blocks it.** Only real blockers. Everything unblocked is the **frontier**, and that's what you hand out.
5. **Show the list**: title, blocked by, what the person gets. Ask what to split, merge or drop. Skip this if they said to go ahead.
6. **Publish** blockers first, so later tickets can point at real numbers. Use the tracker's own blocking links.

One mechanical change across the whole codebase doesn't slice. **Expand** (add the new form beside the old), **move** callers over in batches, then **contract** (remove the old form). Each batch stays green.

```markdown
## What to build
What works when this is done, from the user's side. No file paths: they go stale.

## Acceptance criteria
- [ ] something another agent can check

## Blocked by
- #12, or "None, it can start now"
```

## A map

One issue, or a file if there's no tracker, that points to decisions. The reasoning stays in each ticket.

```markdown
## Destination      what being finished looks like, in two lines
## Decided          one line per closed ticket, with its link
## Not clear yet    questions you can feel but can't word precisely
## Out of scope     what you ruled out, and why
```

1. **Name the destination** with the person. It sets the scope.
2. **Go wide before deep.** List open decisions across the whole thing.
3. **Ticket a question once you can word it exactly**, even if you can't answer it. Leave the rest under "Not clear yet".
4. **Resolve them one at a time**, each by the right means:
   - *Research:* an agent finds the fact. These can run side by side.
   - *Prototype:* something rough for the person to react to.
   - *Conversation:* the person decides. Never answer for them.
   - *Errand:* a job that must happen before anyone can decide.
5. **After each answer**, close the ticket, add its line to "Decided", and turn whatever became clear into new tickets. If it falls beyond the destination, close it and move it to "Out of scope".
6. When nothing is undecided, cut build tickets.

Call tickets by their titles when you talk to the person. Numbers alone mean nothing to them.
