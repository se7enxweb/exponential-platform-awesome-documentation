#!/usr/bin/env python3
# Build an Awesome Exponential list (README.md) and its WHOLE_LIST pages from
# the public GitHub metadata of the 7x accounts. The same script builds the
# Exponential list and the Exponential Platform list: scripts/config.json
# names the list, scripts/domains.json (identical in both repositories)
# decides which list each repository belongs to.
#
# Copyright (C) 1998 - 2026 Exponential Foundation and 7x; All rights reserved.
# Permission is granted to copy, distribute and/or modify this document under
# the terms of the GNU Free Documentation License, Version 1.3 or any later
# version published by the Free Software Foundation; with no Invariant
# Sections, no Front-Cover Texts, and no Back-Cover Texts.
#
# Usage:
#   GITHUB_TOKEN=... python3 scripts/build.py            # fetch and write
#   python3 scripts/build.py --from-cache                 # rebuild from data/cache.json
#
# Only public, non-archived repositories are listed. The script needs Python
# 3.8+ and nothing else. It is rate-limit friendly: GraphQL pages with a pause
# between them, and it stops cleanly when GitHub asks it to wait too long.

import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(ROOT, "scripts", "config.json")
DOMAINS = os.path.join(ROOT, "scripts", "domains.json")
CLASSIFIED = os.path.join(ROOT, "data", "classification.json")
CACHE = os.path.join(ROOT, "data", "cache.json")
STATS = os.path.join(ROOT, "data", "stats.json")

NOTICE = (
    "Copyright (C) 1998 - 2026 Exponential Foundation and 7x; All rights reserved. "
    "Permission is granted to copy, distribute and/or modify this document under the terms "
    "of the GNU Free Documentation License, Version 1.3 or any later version published by "
    "the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no "
    "Back-Cover Texts. A copy of the license is included in the file [LICENSE](LICENSE)."
)

# --------------------------------------------------------------------------
# GitHub access
# --------------------------------------------------------------------------


def token():
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        return tok
    try:
        return subprocess.check_output(["gh", "auth", "token"], text=True).strip()
    except Exception:
        sys.exit("FAIL: set GITHUB_TOKEN or log in with gh")


def graphql(tok, query, variables, tries=6):
    body = json.dumps({"query": query, "variables": variables}).encode()
    delay = 10
    for attempt in range(tries):
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=body,
            headers={"Authorization": "bearer " + tok, "User-Agent": "awesome-exponential-builder"},
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as res:
                out = json.loads(res.read().decode())
        except urllib.error.HTTPError as e:
            wait = int(e.headers.get("Retry-After") or delay)
            if e.code in (403, 429, 502, 503, 504) and wait <= 900:
                print("  GitHub said %s, waiting %ss" % (e.code, wait), file=sys.stderr)
                time.sleep(wait)
                delay *= 2
                continue
            raise
        except urllib.error.URLError:
            time.sleep(delay)
            delay *= 2
            continue
        if out.get("errors") and not out.get("data"):
            msg = json.dumps(out["errors"])[:300]
            if "timeout" in msg.lower() or "something went wrong" in msg.lower():
                time.sleep(delay)
                delay *= 2
                continue
            sys.exit("FAIL: GraphQL error " + msg)
        rl = (out.get("data") or {}).get("rateLimit") or {}
        if rl and rl.get("remaining", 1000) < 50:
            print("  rate limit low, stopping cleanly; rerun later", file=sys.stderr)
            sys.exit(2)
        return out["data"]
    sys.exit("FAIL: GitHub did not answer after %d tries" % tries)


BLOBS = """
        readme1: object(expression: "HEAD:README.md") { ... on Blob { text } }
        readme2: object(expression: "HEAD:readme.md") { ... on Blob { text } }
        readme3: object(expression: "HEAD:README") { ... on Blob { text } }
        readme4: object(expression: "HEAD:README.markdown") { ... on Blob { text } }
        readme5: object(expression: "HEAD:README.txt") { ... on Blob { text } }
"""

META = """
        composer: object(expression: "HEAD:composer.json") { ... on Blob { text } }
        extxml: object(expression: "HEAD:extension.xml") { ... on Blob { text } }
        ezinfo: object(expression: "HEAD:ezinfo.php") { __typename }
        settings: object(expression: "HEAD:settings") { __typename }
        bundlefile: object(expression: "HEAD:src") { __typename }
"""

QUERY = """
query($login: String!, $after: String, $n: Int!) {
  rateLimit { remaining resetAt }
  repositoryOwner(login: $login) {
    repositories(first: $n, after: $after, privacy: PUBLIC, ownerAffiliations: OWNER,
                 orderBy: {field: NAME, direction: ASC}) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        name description url homepageUrl isFork isArchived isPrivate pushedAt
        primaryLanguage { name }
        repositoryTopics(first: 20) { nodes { topic { name } } }
        parent { nameWithOwner }
        %s
      }
    }
  }
}
"""


def fetch_account(tok, login, detailed, pause):
    q = QUERY % ((BLOBS if detailed else "") + META)
    n = 20 if detailed else 50
    after, repos = None, []
    while True:
        data = graphql(tok, q, {"login": login, "after": after, "n": n})
        owner = data.get("repositoryOwner")
        if not owner:
            print("  %s: not found" % login, file=sys.stderr)
            return []
        page = owner["repositories"]
        for r in page["nodes"]:
            repos.append(slim(r, detailed))
        print("  %s: %d of %d" % (login, len(repos), page["totalCount"]), file=sys.stderr)
        if not page["pageInfo"]["hasNextPage"]:
            return repos
        after = page["pageInfo"]["endCursor"]
        time.sleep(pause)


def blob(r, key):
    o = r.get(key)
    return o.get("text") if isinstance(o, dict) else None


def slim(r, detailed):
    out = {
        "name": r["name"],
        "description": (r.get("description") or "").strip(),
        "homepage": (r.get("homepageUrl") or "").strip(),
        "url": r["url"],
        "fork": r["isFork"],
        "archived": r["isArchived"],
        "private": r["isPrivate"],
        "pushed": r.get("pushedAt"),
        "language": (r.get("primaryLanguage") or {}).get("name"),
        "topics": [t["topic"]["name"] for t in (r.get("repositoryTopics") or {}).get("nodes", [])],
        "parent": (r.get("parent") or {}).get("nameWithOwner"),
    }
    out["files"] = [k for k in ("ezinfo", "settings", "bundlefile") if r.get(k)]
    out["composer"] = composer_facts(blob(r, "composer"))
    ext = blob(r, "extxml")
    out["summary"] = []
    if ext:
        out["files"].append("extxml")
        m = re.search(r"<status>\s*([A-Za-z ]+?)\s*</status>", ext)
        if m:
            out["extxml_status"] = m.group(1).strip().lower()
    if detailed:
        readme = None
        for k in ("readme1", "readme2", "readme3", "readme4", "readme5"):
            readme = blob(r, k)
            if readme:
                break
        out["summary"] = summarize(readme or "")
        if not out["summary"] and ext:
            m = re.search(r"<description>(.*?)</description>", ext, re.S)
            if m:
                out["summary"] = summarize(m.group(1))
    return out


def composer_facts(text):
    if not text:
        return {}
    try:
        c = json.loads(text)
    except Exception:
        return {}
    req = c.get("require") or {}
    extra = c.get("extra") or {}
    exp = extra.get("exponential") if isinstance(extra.get("exponential"), dict) else {}
    lic = c.get("license")
    if isinstance(lic, list):
        lic = " or ".join(lic)
    return {
        "name": c.get("name"),
        "type": c.get("type"),
        "php": req.get("php") if isinstance(req, dict) else None,
        "license": lic,
        "status": (exp.get("status") or "").lower() or None,
        "replaced_by": exp.get("replaced-by"),
        "require": dict((k.lower(), str(v)) for k, v in (req if isinstance(req, dict) else {}).items()),
    }


# --------------------------------------------------------------------------
# Text cleanup
# --------------------------------------------------------------------------

OLD_NAME = re.compile(r"(?<![\w/.@-])e[zZ][ _]?[pP]ublish(?![\w/.@-])")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")
INTERNAL_HOST = re.compile(r"\balpha\.[\w-]+\.[a-z]{2,}", re.I)


def product_name(text):
    """The product is called Exponential; rename the old product name in prose."""
    text = re.sub(r"(?<![\w/.@-])e[zZ][ _]?[pP]ublish (Legacy|legacy)(?![\w/.@-])", "Exponential", text)
    return OLD_NAME.sub("Exponential", text)


def plain(text):
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[!\[[^\]]*\]\([^)]*\)\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\[[^\]]*\]", r"\1", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"[*]{1,3}([^*\n]+)[*]{1,3}", r"\1", text)
    text = re.sub(r"(?<![\w])_{1,2}([^_\n]+)_{1,2}(?![\w])", r"\1", text)
    text = text.replace("`", "")
    text = EMAIL.sub(" ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def clip(text, limit):
    if len(text) <= limit:
        return text
    cut = text[:limit]
    m = re.search(r"^(.*[.!?])\s", cut)
    if m and len(m.group(1)) > limit * 0.5:
        return m.group(1)
    return cut.rsplit(" ", 1)[0].rstrip(",;:") + " ..."


def summarize(md, paragraphs=4, limit=260, total=600):
    """Up to four short prose paragraphs from a README."""
    md = re.sub(r"```.*?```", "\n\n", md, flags=re.S)
    md = re.sub(r"~~~.*?~~~", "\n\n", md, flags=re.S)
    md = re.sub(r"(?m)^\s*[=\-]{3,}\s*$", "\n", md)
    out, used = [], 0
    for block in re.split(r"\n\s*\n", md):
        lines = [l for l in block.strip().splitlines() if l.strip()]
        if not lines:
            continue
        first = lines[0].lstrip()
        if first.startswith(("#", "|", ">", "<", "[!", "!", "    ", "\t")):
            continue
        if re.match(r"^([-*+]|\d+[.)])\s", first):
            continue
        text = plain(" ".join(lines))
        if text.endswith(":") or re.search(r"(?i)licen[sc]ed under|\blicen[sc]e\b|copyright", text):
            continue
        if len(text) < 60 or not re.search(r"[a-z]{3}", text) or text.count(" ") < 8:
            continue
        if INTERNAL_HOST.search(text) or re.search(r"(?i)\b(password|passwd|secret|api[_ ]key)\s*[:=]", text):
            continue
        if re.search(r"(?i)^(table of contents|contents|license|copyright|install(ation)?:?)\b", text):
            continue
        text = clip(product_name(text), limit)
        if text in out:
            continue
        out.append(text)
        used += len(text)
        if len(out) >= paragraphs or used >= total:
            break
    return out


SPELLING = {
    "atom": "Atom", "github": "GitHub", "javascript": "JavaScript", "phpstorm": "PhpStorm",
    "postgres": "PostgreSQL", "postgresql": "PostgreSQL", "typescript": "TypeScript", "docker": "Docker",
    "expo": "Expo", "git": "Git", "graphql": "GraphQL", "inkscape": "Inkscape", "k8s": "Kubernetes",
    "linux": "Linux", "mysql": "MySQL", "php": "PHP", "redis": "Redis", "slack": "Slack", "solr": "Solr",
    "sveltekit": "SvelteKit", "symfony": "Symfony", "webpack": "Webpack", "jquery": "jQuery",
    "wordpress": "WordPress", "mongodb": "MongoDB", "nodejs": "Node.js", "npm": "npm", "json": "JSON",
    "macos": "macOS", "ios": "iOS", "youtube": "YouTube", "paypal": "PayPal", "sqlite": "SQLite",
    "elasticsearch": "Elasticsearch", "nginx": "nginx", "oauth": "OAuth", "html5": "HTML5", "css3": "CSS3",
}


def spell(text):
    """Write product names the way awesome-lint expects (prose only, not identifiers)."""
    def fix(m):
        w = m.group(0)
        right = SPELLING.get(w.lower())
        return right if right and w != right else w
    return re.sub(r"(?<![\w./@#:$-])[A-Za-z][A-Za-z0-9]*(?![\w/@-]|\.[A-Za-z])", fix, text)


def balance(text):
    if text.count('"') % 2:
        text = text.replace('"', "")
    if text.count("(") != text.count(")"):
        text = text.replace("(", "").replace(")", "")
    if text.count("“") != text.count("”"):
        text = text.replace("“", "").replace("”", "")
    return text


def sentence(desc):
    d = product_name(plain(desc)).strip()
    d = re.sub(r"\s+", " ", d)
    if not d:
        return ""
    d = spell(balance(d))
    d = d[0].upper() + d[1:]
    if not re.search(r"[.!?]$", d):
        d += "."
    return d


def esc(text):
    """Markdown-safe inline text."""
    return text.replace("|", "/").replace("[", "(").replace("]", ")").replace("<", "&lt;").replace(">", "&gt;")


def php_words(constraint):
    """A Composer PHP constraint in words: esc() would turn ">=8.1" into ")=8.1"."""
    c = re.sub(r"\s*\|\|?\s*", " or ", constraint.strip())
    for op, word in ((">=", "≥ "), ("<=", "≤ "), (">", "above "), ("<", "below ")):
        c = c.replace(op, word)
    return re.sub(r"\s+", " ", c).strip()


# --------------------------------------------------------------------------
# Categories
# --------------------------------------------------------------------------


def load_config():
    with open(CONFIG) as f:
        return json.load(f)


def haystack(r):
    return " ".join([r["name"], r["description"], " ".join(r["topics"])]).lower()


def rule_matches(rule, r):
    name = r["name"]
    comp = r.get("composer") or {}
    if "names" in rule:
        return any(re.search(p, name) for p in rule["names"])
    if "files" in rule:
        return any(f in r.get("files", []) for f in rule["files"])
    if "composer_types" in rule:
        return (comp.get("type") or "").lower() in rule["composer_types"]
    if "require" in rule:
        return any(re.search(rule["require"], k) for k in (comp.get("require") or {}))
    if "topics" in rule:
        return any(t in r["topics"] for t in rule["topics"])
    if "words" in rule:
        return bool(re.search(rule["words"], " ".join([name, r["description"]]), re.I))
    if "parents" in rule:
        return bool(r["fork"] and re.search(rule["parents"], (r.get("parent") or "/").split("/")[0]))
    if "accounts" in rule:
        return r.get("account") in rule["accounts"]
    return False


def domain_of(r, domains):
    """First matching rule wins; returns (domain or None, reason, ambiguous)."""
    hits = [rule for rule in domains["rules"] if rule_matches(rule, r)]
    if not hits:
        return None, "no rule matched", False
    first = hits[0]
    strong_other = [h for h in hits[1:] if h["domain"] != first["domain"] and h.get("strong")]
    weak_other = [h for h in hits[1:] if h["domain"] != first["domain"]]
    if strong_other and first.get("strong"):
        ambiguous = "strong"
    elif weak_other and not first.get("strong") and "names" not in first:
        ambiguous = "weak"
    else:
        ambiguous = False
    shown = strong_other if ambiguous == "strong" else weak_other
    why = first["why"] + ("; also: " + "; ".join(h["why"] for h in shown) if ambiguous else "")
    return first["domain"], why, ambiguous


def platform_line(r):
    """The newest Platform line a repository targets, from its composer.json require."""
    req = (r.get("composer") or {}).get("require") or {}
    lines = set()
    for k, c in req.items():
        majors = set(int(x) for x in re.findall(r"(?<![\d.])(\d+)(?=\.|\b)", c))
        if k.startswith("ibexa/"):
            lines.update("ibexa%d" % m for m in majors & {3, 4, 5})
        elif k == "ezsystems/ezplatform-kernel":
            lines.add("ibexa3")
        elif k == "ezsystems/ezpublish-kernel":
            lines.update({7: "ezp2", 6: "ezp1", 5: "p5"}[m] for m in majors & {5, 6, 7})
        elif k.startswith("ezsystems/ezplatform-"):
            lines.update({2: "ibexa3", 1: "ezp2"}[m] for m in majors & {1, 2})
    for line in ("ibexa5", "ibexa4", "ibexa3", "ezp2", "ezp1", "p5"):
        if line in lines:
            return line
    return None


def classify(r, cfg):
    name = r["name"]
    text = haystack(r)
    owner = (r.get("parent") or "/").split("/")[0]
    ext = None
    for cat in cfg["categories"]:
        if "fork" in cat and cat["fork"] != r["fork"]:
            continue
        if "lines" in cat:
            if r.get("line") in cat["lines"]:
                return cat["id"]
            continue
        if cat.get("not_extension") and strict_extension(r):
            continue
        if cat.get("extension"):
            if ext is None:
                ext = is_extension(r, cfg)
            if not ext:
                continue
        if any(re.search(pat, name, re.I) for pat in cat.get("names", [])):
            return cat["id"]
        if cat.get("parents") and r["fork"] and re.search(cat["parents"], owner, re.I):
            return cat["id"]
        if cat.get("words") and re.search(cat["words"], text, re.I):
            return cat["id"]
    if ext is None:
        ext = is_extension(r, cfg)
    return cfg["fallback"] if ext else cfg["fallback_other"]


def strict_extension(r):
    """Labeled or packaged as an Exponential extension."""
    comp = r.get("composer") or {}
    return "exponential-extension" in r["topics"] or comp.get("type") in ("ezpublish-legacy-extension", "exponential-extension")


def is_extension(r, cfg):
    if "exponential-extension" in r["topics"]:
        return True
    comp = r.get("composer") or {}
    if comp.get("type") in ("ezpublish-legacy-extension", "exponential-extension"):
        return True
    if re.search(cfg["upstream_names"], r["name"], re.I):
        return False
    return bool(re.search(cfg["extension_words"], haystack(r), re.I)) or not r["fork"]


# --------------------------------------------------------------------------
# Status
# --------------------------------------------------------------------------

STATUS = [
    ("supported", "✅", "Officially Supported"),
    ("approved", "☑️", "Officially Approved"),
    ("community", "🤝", "Official Community Project"),
    ("deprecated", "⛔", "Officially Deprecated"),
]
DEFAULT = ("📦", "Installed by default")
PENDING = ("⏳", "Status pending")


def status_of(r):
    """GitHub topics, then status_overrides in config.json, then composer.json, then extension.xml."""
    for key, _, _ in STATUS:
        if key in r["topics"]:
            return key
    if r.get("status_override") in ("supported", "approved", "community", "deprecated"):
        return r["status_override"]
    comp = (r.get("composer") or {}).get("status")
    if comp in ("supported", "approved", "community", "deprecated"):
        return comp
    ext = r.get("extxml_status")
    if ext:
        ext = ext.replace("community project", "community")
        if ext in ("supported", "approved", "community", "deprecated"):
            return ext
    return None


def badges(r):
    s = status_of(r)
    out = []
    if s:
        icon, label = [(i, l) for k, i, l in STATUS if k == s][0]
        out.append((icon, label))
    else:
        out.append(PENDING)
    if r.get("default_installed"):
        out.append(DEFAULT)
    return out


def legend(pending=False):
    """The pending mark is explained only where an entry actually shows it."""
    items = ["%s %s" % (icon, label) for _, icon, label in STATUS]
    items.append("%s %s" % DEFAULT)
    if pending:
        items.append("%s %s (no public status label yet)" % PENDING)
    return " · ".join(items)


# --------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------


def anchor(title):
    a = title.strip().lower()
    a = re.sub(r"[^\w\- ]", "", a)
    return a.replace(" ", "-")


def entry(r, detailed=True):
    desc = sentence(r["description"])
    if re.sub(r"[^a-z0-9]", "", desc.lower()) == re.sub(r"[^a-z0-9]", "", r["name"].lower()):
        desc = ""
    if not desc and r.get("summary"):
        desc = sentence(r["summary"][0])
    if not desc:
        desc = "Repository of the %s project." % r["name"]
    low = desc.lower()
    for nm in (r["name"].lower(), r["name"].lower().replace("_", " ").replace("-", " ")):
        if low.startswith(nm) and len(desc) > len(nm) + 10:
            rest = re.sub(r"^[\s:,.\-–—]*(is|are|provides|-)?\s*", "", desc[len(nm):])
            rest = re.sub(r"^(a|an|the)\s", lambda m: m.group(0), rest)
            if rest:
                desc = rest[0].upper() + rest[1:]
            break
    desc = esc(balance(clip(desc, 220 if detailed else 130)))
    if desc and not desc[0].isupper():
        desc = desc[0].upper() + desc[1:]
    line = "- [%s](%s) - %s" % (r["name"], r["url"], desc)
    if not detailed:
        return [line]
    marks = " ".join("%s %s" % b for b in badges(r))
    facts = []
    comp = r.get("composer") or {}
    if comp.get("name"):
        facts.append("Composer: `%s`" % comp["name"])
    if comp.get("php"):
        facts.append("PHP %s" % php_words(comp["php"]))
    if comp.get("license"):
        facts.append("License: %s" % comp["license"])
    if r.get("language"):
        facts.append(r["language"])
    if r.get("parent"):
        facts.append("Fork of `%s`" % r["parent"])
    if comp.get("replaced_by"):
        facts.append("Replaced by `%s`" % comp["replaced_by"])
    out = [line, ""]
    out.append("  <details><summary>%s</summary>" % esc(marks))
    out.append("")
    used = 0
    for p in (r.get("summary") or [])[:4]:
        if p.endswith(":") or p.rstrip(".") in desc or re.search(r"(?i)licen[sc]ed under|copyright", p):
            continue
        p = re.sub(r"^\s*([*+-]|\d+[.)])\s+", "", p).replace("*", "")
        p = re.sub(r"(?<!\w)_+|_+(?!\w)", "", p).strip()
        if len(p) < 60:
            continue
        p = esc(balance(clip(spell(balance(p)), 260)))
        if used + len(p) > 560:
            break
        used += len(p)
        out.append("  " + p)
        out.append("")
    tail = esc(" · ".join(facts) if facts else "No package metadata.")
    if PACKAGIST.match(r.get("homepage") or ""):
        tail += " · [Packagist](%s)" % r["homepage"]
    out.append("  " + tail)
    out.append("")
    out.append("  </details>")
    out.append("")
    return out


PACKAGIST = re.compile(r"^https://packagist\.org/packages/[\w.-]+/[\w.-]+$")


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)


def build_readme(cfg, repos):
    cats = {c["id"]: c for c in cfg["categories"]}
    order = cfg["readme_order"]
    groups = {}
    for r in repos:
        groups.setdefault(r["category"], []).append(r)
    lines = []
    lines.append("# %s [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)" % cfg["title"])
    lines.append("")
    lines.append(cfg["intro"])
    lines.append("")
    lines.append(cfg["see_also"])
    lines.append("")
    lines.append(cfg["intro2"])
    lines.append("")
    lines.append("## Contents")
    lines.append("")
    lines.append("- [Status legend](#status-legend)")
    seen_parent = set()
    for cid in order:
        c = cats[cid]
        if cid not in groups:
            continue
        if c.get("parent") and c["parent"] not in seen_parent:
            seen_parent.add(c["parent"])
            lines.append("- [%s](#%s)" % (c["parent"], anchor(c["parent"])))
        indent = "  " if c.get("parent") else ""
        lines.append("%s- [%s](#%s)" % (indent, c["title"], anchor(c["title"])))
    lines.append("- [Whole list](#whole-list)")
    lines.append("")
    lines.append("## Status legend")
    lines.append("")
    lines.append(cfg["legend_intro"])
    lines.append("")
    lines.append(legend(any(status_of(r) is None for r in repos)))
    lines.append("")
    seen_parent = set()
    for cid in order:
        c = cats[cid]
        if cid not in groups:
            continue
        if c.get("parent") and c["parent"] not in seen_parent:
            seen_parent.add(c["parent"])
            lines.append("## %s" % c["parent"])
            lines.append("")
            lines.append(cfg["parent_summaries"][c["parent"]])
            lines.append("")
        lines.append("%s %s" % ("###" if c.get("parent") else "##", c["title"]))
        lines.append("")
        lines.append(c["summary"])
        lines.append("")
        for r in sorted(groups[cid], key=lambda r: r["name"].lower()):
            lines.extend(entry(r, detailed=c.get("detailed", True)))
        if lines[-1] != "":
            lines.append("")
    lines.append("## Whole list")
    lines.append("")
    lines.append(cfg["whole_list_intro"])
    lines.append("")
    lines.append("## Contributing")
    lines.append("")
    lines.append("Contributions are welcome. Read the [contribution guidelines](contributing.md) first.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(NOTICE)
    lines.append("")
    return "\n".join(lines)


def build_whole(cfg, accounts, cats):
    total = sum(len(v) for v in accounts.values())
    idx = ["# %s" % cfg["whole_title"], ""]
    idx.append(
        cfg["whole_lead"] + " One outline per account: grouped by category, then alphabetical, one line per "
        "repository. No pagination: use your browser's find (Ctrl+F) to jump to a name. "
        "Built %s by `scripts/build.py`; %d repositories in %d accounts." % (time.strftime("%Y-%m-%d"), total, len(accounts))
    )
    idx.append("")
    idx.append(cfg["see_also_whole"])
    idx.append("")
    idx.append("The curated list with summaries and status is the [README](README.md).")
    idx.append("")
    idx.append("## Accounts")
    idx.append("")
    for acc in cfg["accounts"]:
        login = acc["login"]
        repos = accounts.get(login, [])
        idx.append("- [%s](whole-list/%s.md) - %s %d repositories in this list." % (login, login, acc["about"], len(repos)))
    idx.append("")
    idx.append("## Outline")
    idx.append("")
    pages = {}
    for acc in cfg["accounts"]:
        login = acc["login"]
        repos = accounts.get(login, [])
        groups = {}
        for r in repos:
            groups.setdefault(r["category"], []).append(r)
        page = ["# %s" % login, "", "%s %d of its public repositories belong to this list; see [github.com/%s](https://github.com/%s) for the account." % (acc["about"], len(repos), login, login), "",
                "Back to the [whole list](../WHOLE_LIST.md) or the [curated list](../README.md).", ""]
        idx.append("- **%s** (%d)" % (login, len(repos)))
        if not repos:
            page.append("No public repositories.")
        page.append("Contents: " + " · ".join(
            "[%s (%d)](#%s)" % (cats[c]["title"], len(groups[c]), anchor(cats[c]["title"])) for c in cfg["readme_order"] if c in groups))
        page.append("")
        for cid in cfg["readme_order"]:
            if cid not in groups:
                continue
            idx.append("  - [%s](whole-list/%s.md#%s) (%d)" % (cats[cid]["title"], login, anchor(cats[cid]["title"]), len(groups[cid])))
            page.append("## %s" % cats[cid]["title"])
            page.append("")
            for r in sorted(groups[cid], key=lambda r: r["name"].lower()):
                desc = esc(clip(sentence(r["description"]), 140)) or "No description."
                icon = ""
                s = status_of(r)
                if s:
                    icon = [i for k, i, _ in STATUS if k == s][0] + " "
                page.append("- %s[%s](%s) - %s" % (icon, r["name"], r["url"], desc))
            page.append("")
        page.append("---")
        page.append("")
        page.append(NOTICE.replace("(LICENSE)", "(../LICENSE)"))
        page.append("")
        pages[login] = "\n".join(page)
    idx.append("")
    idx.append("## Status icons")
    idx.append("")
    idx.append(legend())
    idx.append("")
    idx.append("---")
    idx.append("")
    idx.append(NOTICE)
    idx.append("")
    return "\n".join(idx), pages


def default_installed(tok, cfg):
    """Packages the kernel and the PHP floor metapackage require are installed by default."""
    names = set()
    for url in cfg["default_sources"]:
        req = urllib.request.Request(url, headers={"User-Agent": "awesome-exponential-builder"})
        try:
            with urllib.request.urlopen(req, timeout=60) as res:
                c = json.loads(res.read().decode())
        except Exception as e:
            print("  %s not read (%s)" % (url, e), file=sys.stderr)
            continue
        names.update(k.lower() for k in (c.get("require") or {}))
    return names


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-cache", action="store_true")
    ap.add_argument("--pause", type=float, default=1.5)
    ap.add_argument("--fetch-only", action="store_true")
    a = ap.parse_args()
    cfg = load_config()
    if a.from_cache:
        with open(CACHE) as f:
            data = json.load(f)
    else:
        tok = token()
        data = {"accounts": {}, "default": []}
        for acc in cfg["accounts"]:
            data["accounts"][acc["login"]] = fetch_account(tok, acc["login"], acc.get("detailed", False), a.pause)
            time.sleep(a.pause)
        data["default"] = sorted(default_installed(tok, cfg))
        write(CACHE, json.dumps(data, indent=1, sort_keys=True) + "\n")
        if a.fetch_only:
            print("PASS: fetched")
            return
    default = set(data["default"])
    with open(DOMAINS) as f:
        domains = json.load(f)
    cats = {c["id"]: c for c in cfg["categories"]}
    accounts = {}
    classified = []
    for login, repos in data["accounts"].items():
        keep = []
        for r in repos:
            if r["private"] or r["archived"] or re.search(cfg["never_list"], r["name"], re.I):
                continue
            r.setdefault("summary", [])
            r.setdefault("files", [])
            r["account"] = login
            r["status_override"] = (cfg.get("status_overrides") or {}).get("%s/%s" % (login, r["name"]))
            dom, why, amb = domain_of(r, domains)
            classified.append({"account": login, "name": r["name"], "list": dom or "none", "why": why, "ambiguous": amb})
            if dom != cfg["domain"]:
                continue
            r["line"] = platform_line(r)
            r["category"] = classify(r, cfg)
            name = ((r.get("composer") or {}).get("name") or "").lower()
            r["default_installed"] = bool(name and name in default)
            keep.append(r)
        accounts[login] = keep
    primary = cfg["accounts"][0]["login"]
    write(os.path.join(ROOT, "README.md"), build_readme(cfg, accounts[primary]))
    index, pages = build_whole(cfg, accounts, cats)
    write(os.path.join(ROOT, "WHOLE_LIST.md"), index)
    for login, text in pages.items():
        write(os.path.join(ROOT, "whole-list", login + ".md"), text)
    stats = {"built": time.strftime("%Y-%m-%d"), "accounts": {k: len(v) for k, v in accounts.items()},
             "primary_by_category": {}, "primary_by_status": {}}
    for r in accounts[primary]:
        t = cats[r["category"]]["title"]
        stats["primary_by_category"][t] = stats["primary_by_category"].get(t, 0) + 1
        s = status_of(r) or "pending"
        stats["primary_by_status"][s] = stats["primary_by_status"].get(s, 0) + 1
        if r["default_installed"]:
            stats["primary_by_status"]["default"] = stats["primary_by_status"].get("default", 0) + 1
    stats["lists"] = {}
    for c in classified:
        stats["lists"][c["list"]] = stats["lists"].get(c["list"], 0) + 1
    stats["ambiguous"] = {"strong": sum(1 for c in classified if c["ambiguous"] == "strong"),
                          "weak": sum(1 for c in classified if c["ambiguous"] == "weak")}
    write(STATS, json.dumps(stats, indent=1, sort_keys=True) + "\n")
    write(CLASSIFIED, json.dumps(classified, indent=0, sort_keys=True) + "\n")
    print("PASS: %s" % json.dumps(stats["accounts"]))


if __name__ == "__main__":
    main()
