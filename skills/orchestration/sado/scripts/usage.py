#!/usr/bin/env python3
"""Where the tokens went in recent Claude Code runs, by model and by kind.

    python3 usage.py [hours] [--price tier=input,output,read,write5m,write1h ...]

Reads the logs on this computer and sends nothing. Without prices it shows
tokens. With prices per million tokens (look up today's) it shows cost shares.
"""
import collections, glob, json, os, sys, time

args = sys.argv[1:]
prices, hours = {}, 24.0
while args:
    a = args.pop(0)
    if a == "--price" and args:
        tier, numbers = args.pop(0).split("=", 1)
        prices[tier] = [float(n) for n in numbers.split(",")]
        if len(prices[tier]) != 5:
            sys.exit("a price is five numbers: input,output,read,write5m,write1h")
    elif a in ("-h", "--help"):
        sys.exit(__doc__)
    else:
        hours = float(a)

since = time.time() - hours * 3600
stamp = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(since))
root = os.path.join(os.environ.get("CLAUDE_CONFIG_DIR", os.path.expanduser("~/.claude")), "projects")
kinds = ["input", "written", "re-read", "saved 5m", "saved 1h"]
seen = {}
for path in glob.glob(os.path.join(glob.escape(root), "**", "*.jsonl"), recursive=True):
    if os.path.getmtime(path) < since:
        continue
    with open(path, errors="ignore") as lines:
        for line in lines:
            try:
                d = json.loads(line)
            except ValueError:
                continue
            m = d.get("message") if isinstance(d, dict) else None
            u = m.get("usage") if isinstance(m, dict) else None
            if not u or d.get("type") != "assistant" or d.get("timestamp", "") < stamp:
                continue
            c = u.get("cache_creation") or {}
            short = c.get("ephemeral_5m_input_tokens", u.get("cache_creation_input_tokens", 0) if not c else 0)
            seen[m.get("id")] = (m.get("model", "?"), [u.get("input_tokens", 0), u.get("output_tokens", 0),
                                 u.get("cache_read_input_tokens", 0), short, c.get("ephemeral_1h_input_tokens", 0)])

by, big, total = collections.defaultdict(lambda: [0.0] * 5), 0.0, 0.0
unpriced = set()
for model, n in seen.values():
    if not any(n):
        continue
    p = next((v for k, v in prices.items() if k in model), None)
    if prices and not p:
        unpriced.add(model)
        continue
    v = [x * y for x, y in zip(n, p)] if p else n
    by[model] = [a + b for a, b in zip(by[model], v)]
    total += sum(v)
    if n[0] + sum(n[2:]) > 200_000:
        big += sum(v)
if not total:
    sys.exit(f"nothing found in the last {hours:g} hours")
print(f"last {hours:g} hours, share of {'cost' if prices else 'tokens (add --price for cost)'}")
for model, v in sorted(by.items(), key=lambda x: -sum(x[1])):
    print(f"{100 * sum(v) / total:5.0f}%  {model}")
print()
for i, kind in enumerate(kinds):
    print(f"{100 * sum(v[i] for v in by.values()) / total:5.0f}%  {kind}")
print(f"\n{100 * big / total:5.0f}%  spent in steps carrying over 200,000 tokens")
if unpriced:
    print("no price given for: " + ", ".join(sorted(unpriced)))
