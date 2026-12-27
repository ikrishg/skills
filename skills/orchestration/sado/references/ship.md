# Ship

Copy the lists into the run file. Each line needs evidence (a command's result, a screenshot, a link) or "doesn't apply, because". Someone who didn't build it does the checking.

## It works

- [ ] Every ticket's criteria met, or moved to a later version by the person
- [ ] Lint, types, tests and a clean production build pass from a fresh clone, with services from `compose.yaml`
- [ ] The main path tried by hand, as a new user, on the real target
- [ ] Empty, full, slow, offline, denied and wrong input all behave
- [ ] Nobody loses work: undo, backups, a way back from each migration
- [ ] What nobody has tested is written down

## The four audits

Run each with a fresh agent and its skills from [fields.md](fields.md). Agree what passes before it starts. All four count as much as working code.

- [ ] **Performance.** Load, input and scrolling on a slow device; size; memory; no layout shift. Numbers, before and after.
- [ ] **Design.** Every screen in Playwright at the widths in [dev-env.md](dev-env.md), light and dark if both exist, with real content. It looks made for this subject, and nothing is cut off, crowded or left as a placeholder.
- [ ] **UX.** Someone new gets the main job done without help. Features can be found. Errors say what to do. Keyboard, screen reader and 200% zoom work.
- [ ] **Marketing.** The first screen says what it is, for whom and why. Every claim is true today. Copy has no filler. Titles, descriptions, sharing pictures, sitemap and structured data are right (SEO). Key facts are plain text that an assistant can quote (AEO). There's one clear next step, and every link works.

For a tool with no interface, audit the README, the first five minutes and the error messages.

## Fit to be public

Assume the first push is permanent: people and archives copy it, and deleting a file leaves it in history. Check **before** a repository is made public, on every branch and commit:

- [ ] `scripts/public-check.py <repo>` is clean, or each hit is explained. It looks for keys, home folders, private emails, large files and photo location data
- [ ] No internal notes, prompts, to-dos, transcripts, customer data or other people's names and pictures without their yes
- [ ] The project stands on its own. No clone lists, "gaps against X" pages, or other companies' names in titles, issues, branches or commits. Naming a product is fine where it's needed and true, such as a file format it reads
- [ ] Where code, text, fonts or pictures came from others, their licence allows it and the credit is there. Standing on your own never means hiding a source
- [ ] Name, logo and look are not confusingly close to someone else's
- [ ] README, licence, security contact and description are true today: no install command that doesn't work yet
- [ ] Issues, pull requests and the website get the same check

If something is already out: revoke a leaked key first, then fix the current version. Rewriting history needs the person's yes.

## Release

- [ ] The person knows what goes live, where, and how to take it back
- [ ] Permission for this release is in the run file
- [ ] Watched after release: errors, main path, links
- [ ] What's next is in the tracker, not in someone's head

## Clean up

After shipping, or when a run is stopped for good. List first, then remove only what this run made.

- [ ] Agents, servers, watchers and schedules stopped
- [ ] Before each delete: list what's running from that folder, read the list, then delete, as separate steps
- [ ] Containers this run started taken down; their data only if it was test data
- [ ] Worktrees and merged branches removed, after checking nothing in them is unmerged or uncommitted
- [ ] Scratch files, test data, test accounts, downloaded models, build output and unused packages removed
- [ ] Debug code, dead files, unused assets and stale docs removed from the repository
- [ ] Temporary keys and access revoked, or listed for the person to revoke
- [ ] The person's own folders, settings and programs as they were, or the difference explained
- [ ] The run file closed and kept outside the repository

When you aren't sure it's yours, leave it and list it.
