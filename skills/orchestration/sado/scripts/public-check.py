#!/usr/bin/env python3
"""What in a Git repository shouldn't be public, in every branch and commit.

    python3 public-check.py [repo] [--name WORD ...]

--name adds words to look for, such as a client, a person or another product.
Keys are never printed. Exit code 1 means there is something to look at. It
finds common slips, not everything: read the repository as well.
"""
import re, subprocess, sys

args, repo, names = sys.argv[1:], ".", []
while args:
    a = args.pop(0)
    if a == "--name" and args:
        names.append(args.pop(0))
    elif a in ("-h", "--help"):
        sys.exit(__doc__)
    else:
        repo = a


def git(*a):
    r = subprocess.run(["git", "-C", repo, *a], capture_output=True)
    if r.returncode:
        sys.exit(r.stderr.decode(errors="replace").strip())
    return r.stdout


SECRET = re.compile(
    rb"-----BEGIN [A-Z ]*PRIVATE KEY-----|\bgh[pousr]_[A-Za-z0-9]{30,}|\bgithub_pat_\w{40,}|\bsk-[A-Za-z0-9_-]{24,}"
    rb"|\bAKIA[0-9A-Z]{16}\b|\bAIza[\w-]{35}|\bxox[abprs]-[\w-]{10,}|\bnpm_[A-Za-z0-9]{36}\b|\bsk_live_\w{16,}"
    rb"|\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis)://[^\s:/@\"']+:[^\s@\"'$<{]{4,}@"
)
HOME = re.compile(rb"(?:/Users/|/home/|[A-Z]:\\Users\\)(?!(?:you|user|username|me|name|runner|shared|node|app)\b)[A-Za-z0-9._-]+", re.I)
MAIL = re.compile(rb"\b[\w.+-]+@(?:gmail|outlook|hotmail|icloud|yahoo|proton|protonmail)\.(?:com|me)\b", re.I)
FILES = re.compile(r"(?:^|/)(?:\.env(?!\.(?:example|sample|template)$)[^/]*|id_(?:rsa|ed25519)|.*\.(?:pem|p12|pfx|key|mobileprovision)|\.DS_Store|RUN\.md|todo\.md|HANDOVER[^/]*|transcript[^/]*)$", re.I)
NAMES = [(n, re.compile(re.escape(n.encode()), re.I)) for n in names]
found = {}


def note(kind, where, what):
    found.setdefault((kind, what), []).append(where)


def look(data, where):
    if SECRET.search(data):
        note("KEY", where, "looks like a secret (not shown)")
    for kind, rx in (("HOME FOLDER", HOME), ("PERSONAL EMAIL", MAIL)):
        for hit in {m.group().decode(errors="replace") for m in rx.finditer(data)}:
            note(kind, where, hit)
    for word, rx in NAMES:
        if rx.search(data):
            note("NAME", where, word)


blobs = {}
for line in git("rev-list", "--objects", "--all").decode(errors="replace").splitlines():
    sha, _, path = line.partition(" ")
    if path:
        blobs.setdefault(sha, path)
sizes = subprocess.run(["git", "-C", repo, "cat-file", "--batch-check=%(objectname) %(objecttype) %(objectsize)"],
                       input="\n".join(blobs).encode(), capture_output=True).stdout.decode().splitlines()
count = 0
for line in sizes:
    sha, kind, size = (line.split() + ["", ""])[:3]
    if kind != "blob":
        continue
    count += 1
    path, size = blobs[sha], int(size)
    if FILES.search(path):
        note("PRIVATE FILE", path, "a file like this rarely belongs in public")
    look(path.encode(), path + " (its name)")
    if size > 5_000_000:
        note("LARGE FILE", path, f"{size / 1e6:.0f} MB")
        if size > 50_000_000:
            note("NOT READ", path, "over 50 MB")
            continue
    data = git("cat-file", "blob", sha)
    # The GPS pointer in EXIF, in either byte order.
    if re.search(r"\.(jpe?g|heic|webp|png|tiff?)$", path, re.I):
        exif = data.find(b"Exif\0\0")
        head = data[exif:exif + 4096] if exif >= 0 else data[:65536] if path.lower().endswith((".heic", ".webp", ".tif", ".tiff")) else b""
        if b"\x88\x25\x00\x04\x00\x00\x00\x01" in head or b"\x25\x88\x04\x00\x01\x00\x00\x00" in head:
            note("PHOTO LOCATION", path, "holds GPS data")
    elif b"\0" not in data[:8000]:
        look(data, path)
for commit in git("log", "--all", "--format=%h%x00%an <%ae>%x00%cn <%ce>%x00%B%x01").split(b"\x01"):
    commit = commit.strip()
    if commit:
        look(commit, "commit " + commit.split(b"\0")[0].decode())
for ref in git("for-each-ref", "--format=%(refname:short)").splitlines():
    look(ref, "branch or tag " + ref.decode(errors="replace"))

for (kind, what), where in sorted(found.items()):
    more = f" and {len(where) - 3} more" if len(where) > 3 else ""
    print(f"{kind}: {what}\n    {', '.join(where[:3])}{more}")
print(f"\n{count} files in all of history, {len(found)} thing(s) to look at. Check issues, pull requests and the website by hand.")
sys.exit(1 if found else 0)
