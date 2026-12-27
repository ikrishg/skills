# Models and cost

Names and prices change. Choose a **tier**, then use the tool's current alias for it (such as `opus`, `sonnet` or `haiku`) and never a version. Look up prices once per run and note the ratio between tiers.

| Tier | Give it | Keep from it |
| --- | --- | --- |
| **Light** (haiku) | finding code and handing over `file:line` notes, running tests and summing up, link checks, screenshots, fixtures, tables, tidying READMEs, small tickets with exact criteria | data safety, access, design, final review |
| **Middle** (sonnet) | owning the run, most building, tests, docs, reviews | what it has failed twice |
| **Heavy** (opus) | architecture, saving and migrating data, security and privacy, new visual design, bugs others gave up on | routine work |

- Anything above the heavy tier costs far more. Ask the person before using it.
- Start low. Two failed tries at the same thing moves it up a tier, with what was tried.
- The checker is at least as strong as the builder when a mistake would hurt.
- A light agent scouting first makes a heavy agent cheaper, because reading is most of the bill.
- Light models may charge more past a context size. Keep their jobs small, but let one that is nearly done finish.
- Track fixes per tier. If a kind of work keeps coming back, that tier is too low for it.

## Where the money goes

In long agent runs, most of the cost is context being saved and read again, not writing. In the run this skill came from it was about three quarters, and one tier had taken over 90% of the total. So:

1. **One ticket, one fresh agent.** Hand over through commits and a short note. Waking an old agent brings back everything it ever read.
2. **Size the ticket, not the agent.** A limit in the brief gets ignored: in one run, nearly a third of the agents passed 150,000 tokens anyway. Give about five small issues, or one hard one. If one still goes past that, make the next ticket smaller.
3. **Mind the cache.** A saved context expires, often after about five minutes, and then is paid for again. Keep other work going during a long command, or finish the turn.
4. **Read narrowly.** Search first, then read the part. Print the last lines of long output. Take few, small screenshots.
5. **Batch small fixes.** An agent can read 45,000 tokens of tools and instructions before its first step, so a one-line fix costs nearly as much as ten. Give one agent several from the same repository.
6. **Don't do it twice.** One review per change, a second only for data, access or money. Keep facts in the run file.
7. **Terse between agents.** `/caveman` cuts what is written, which is the smaller share, so do 1 to 4 first.

## Pace

Check usage before every start with the tool's own command. Look at **both** the short window and the week, and compare each with an even pace to its reset. Filling every window can empty the week in two days. `scripts/usage.py` shows where it went, by model and by kind.

- **Behind:** add an agent, if memory allows.
- **Ahead:** drop to one agent and lighter tiers before you stop. Stopping is the person's call, unless the limit is close. Tell them the day the week would run out at this pace, while there is still a choice.
- **Near a limit:** have agents commit and write their note, then pause. Set the restart for just after the reset, and tell the person the date and time.
