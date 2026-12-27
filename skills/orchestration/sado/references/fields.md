# Fields and their specialists

Enough to brief and judge each field. The specialist does it well.

**Finding a skill:** look at what's installed first. Then search with `npx skills find <topic>`, or the person's own skill finder. Before using a new one, read its `SKILL.md` and scripts as you would a stranger's code, and prefer known authors. `npx skills use <package>@<skill>` tries one without installing; installing needs the person's yes. If a name below isn't available, search for the topic. If nothing fits, use the row.

| Field | Good means | Usual failure | Skills to look for |
| --- | --- | --- | --- |
| **Product** | one person, one job, one reason to choose it | features nobody asked for | `jobs-to-be-done`, `product-marketing`, `obviously-awesome`, `mom-test` |
| **Planning** | thin slices, riskiest first | big-bang tickets | [planning.md](planning.md), `grilling` |
| **Architecture** | easy to change where change is likely | layers for their own sake | `codebase-design`, `system-design`, `ddia-systems` |
| **Building** | smallest change that does it, in the project's style | rewriting neighbours | `lean-build`, `surgical-patch`, `tdd`, the framework's own skill |
| **Bugs** | reproduced first, cause fixed | symptom patched | `diagnosing-bugs`, `investigate-first` |
| **Testing** | behaviour, edge cases, real devices | tests that repeat the code | [dev-env.md](dev-env.md), `verify-and-stop`, `break-ui` |
| **Local setup** | clone to running in a few commands | "works on my machine" | [dev-env.md](dev-env.md) |
| **Security, privacy** | least access, checked on the server; little collected | trusting the page; secrets in history | `security-review`, `release-it` |
| **Data** | a way back for every change | migration without a backup | `migration`, `ddia-systems` |
| **Visual design** | a point of view that fits the subject | the same generated look | `impeccable`, `frontend-design`, `design-taste-frontend`, `unslop-ui` |
| **UX** | a new person gets there unaided | hidden features, empty first screen | `ux-heuristics`, `onboarding`, `web-design-guidelines` |
| **Motion** | explains a change, stops when asked | moves because it can | `animate`, `review-animations`, `animation-performance` |
| **Accessibility** | keyboard, screen reader, contrast, 200% zoom | an automated check and nothing else | `web-design-guidelines`, `break-ui` |
| **Performance** | fast on a slow phone and network | measured only on your machine | `high-perf-browser`, `fix-layout-shift`, `vercel-optimize` |
| **Copy** | specific, true, in the brand's voice | big claims, no proof | [writing.md](writing.md), `copywriting`, `copy-editing` |
| **SEO** | pages worth finding, sound markup | one title everywhere | `seo-audit`, `schema`, `site-architecture` |
| **AI search (AEO)** | clear facts an assistant can quote | facts locked in pictures | `ai-seo` |
| **Conversion, pricing** | one next step, honest reasons | fake urgency | `cro`, `signup`, `pricing` |
| **Launch** | right people, right order, a reply to each | everywhere at once | `launch`, `directory-submissions` |
| **Analytics** | a few numbers that change decisions | tracking everything | `analytics` |
| **Signed-in browser work** | the person's own browser, one named action | passwords in chat | `/aside-browser` |

Some skills can only be started by the person, and refuse when you call them. Name the skill and what it would add, and carry on without it meanwhile.
