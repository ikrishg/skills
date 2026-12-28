# Development environment

## Services run in containers

Databases, queues, caches and mail catchers go in a `compose.yaml` in the project, never installed on the computer. The version is written down, two projects don't clash, a system update can't remove one from under you, and clean-up is one command.

```yaml
name: myproject
services:
  db:
    image: postgres:16-alpine        # same major version as production
    environment:
      POSTGRES_USER: app
      POSTGRES_PASSWORD: local-only  # for this computer, never a real one
      POSTGRES_DB: app
    ports: ["127.0.0.1:55432:5432"]  # this computer only, an unusual port
    volumes: ["db:/var/lib/postgresql/data"]
    healthcheck:
      test: ["CMD", "pg_isready", "-U", "app"]
      interval: 2s
      retries: 30
volumes:
  db:
```

- `docker compose up -d --wait` starts it, `docker compose down` stops it and keeps the data. `down -v` deletes the data, so treat it as a delete.
- Tools such as `psql` and `pg_dump` run inside: `docker compose exec db psql -U app`.
- Commit `compose.yaml`, an `.env.example` without real values, a seed with invented data, and the few commands in the README. A new person goes from clone to running with those alone.
- No Compose on this computer? `docker run` with the same settings works. Ask before installing anything.
- On a Mac the container runtime takes its own share of memory. Give it little, such as `colima start --memory 1`, and stop it when no project needs it.
- **Moving an existing database in:** dump it while the old server still runs, load it, compare row counts, then change the address. Stop the old one last, and only if it's yours.

App code can run on the computer or in a container, whichever the project already does.

## Where work lives

Put clones and worktrees somewhere that lasts, such as `~/.sado/<project>/`. A restart empties temporary folders. It also ends timers and servers, so before suggesting one, push or back up what's unsaved and write in the run file what to start again and how. Give agents full paths: an agent starts in *your* folder, which may not be the project's.

Start the owner in a neutral folder. Some tools stop a background session's agents from editing the folder it started in. Before promising to build in a given folder, have an agent change one line there.

## Look at it with Playwright

Anything with a web interface is opened and used before it's called done, by the builder and again by you.

- **Widths:** 320, 390, 768, 1024 and 1440 or more. Add 200% zoom, dark mode if there is one, and reduced motion.
- **Browsers:** Chromium while building, WebKit and Firefox before shipping.
- **At each width:** the main path clicked through, a screenshot someone looks at, no sideways scroll, no console errors, no failed requests, and the keyboard reaches everything.
- **Content:** empty, long, many and wrong, not only the tidy sample.
- Write it as a script, so the next agent runs it again for almost nothing. A light agent can run it; whoever judges the pictures should be at least middle tier.
- Each agent launches **its own** headless browser. A shared browser tool gets pulled from under one agent by another.
- Full-page screenshots mislead: lazy pictures look missing, fixed bars land mid-page. Scroll there and look again before you call it a bug.
- Playwright's WebKit isn't Safari on an iPhone, and a narrow window isn't a phone. List real devices under "unchecked".

Native apps and command-line tools: run the real thing at several window or terminal sizes instead.
