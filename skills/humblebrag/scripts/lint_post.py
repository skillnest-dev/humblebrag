#!/usr/bin/env python3
"""humblebrag lint: catch the things that get launch posts removed, downvoted or ignored.

Checks a draft against general launch-post rules and the rules of one channel
(reddit, hn, producthunt, x). Standard library only.

    python3 lint_post.py draft.md --channel reddit [--ban "/day" --ban "discord.gg"]
    python3 lint_post.py draft.md --channel hn --json

Draft format: first line is the title (for X, the whole file is the thread, posts
separated by a line containing only ---). For Product Hunt, first line is the
tagline. Everything after the first blank line is the body.
Exit code 1 if any error is found.
"""
from __future__ import annotations

import argparse
import json
import re
import sys

HYPE = [
    "revolutionary", "revolutionize", "game-changer", "game changer", "groundbreaking", "cutting-edge",
    "next-level", "next level", "world-class", "best-in-class", "disrupt", "unleash", "supercharge",
    "10x", "insane", "mind-blowing", "magic", "ultimate", "the best", "must-have", "effortless",
]
AI_TELLS = [
    "delve", "seamless", "seamlessly", "elevate", "unlock", "leverage", "empower", "robust", "streamline",
    "in today's fast-paced", "ever-evolving", "it's worth noting", "dive into", "navigate the", "tapestry",
    "a testament to", "harness the power", "look no further", "whether you're", "embark",
]
BEG = re.compile(r"\b(upvote|up-vote|please vote|support me on product hunt|go vote|smash that)\b", re.I)
MONEY = r"\$\s?\d[\d,.]*\s?[kKmM]?(?:\s?(?:/|per )\s?(?:day|week|month|mo|yr|year))?"
INCOME = re.compile(
    r"\b(?:making|made|earn(?:ed|ing)?|revenue|profit|income|sales|mrr|arr)\b[^.\n]{0,40}?" + MONEY
    + r"|" + MONEY + r"[^.\n]{0,25}?\b(?:revenue|profit|income|mrr|arr|in sales)\b"
    + r"|\b\d[\d,.]*\s?[kK]?\s?(?:mrr|arr)\b", re.I)
SLASH_PERIOD = re.compile(r"\S/(?:day|mo|month|week|yr)\b", re.I)
URL = re.compile(r"https?://\S+")
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")

CHANNELS = {
    "reddit": {"title_max": 300, "title_soft": 120},
    "hn": {"title_max": 80},
    "producthunt": {"tagline_max": 60, "desc_max": 260},
    "x": {"post_max": 280},
}


def issue(level, title, detail):
    return {"level": level, "title": title, "detail": detail}


def words_found(text, words):
    low = text.lower()
    return sorted({w for w in words if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", low)})


def split(text):
    text = text.replace("\r\n", "\n").strip("\n")
    lines = text.split("\n")
    title = lines[0].lstrip("# ").strip() if lines else ""
    body = "\n".join(lines[1:]).strip()
    return title, body


def lint(text, channel, bans):
    out = []
    add = out.append
    title, body = split(text)
    full = text

    # --- general rules (all channels)
    for b in bans:
        if b.lower() in full.lower():
            add(issue("error", f'Contains banned string "{b}"', "This community's rules forbid it. Reword without it."))
    if BEG.search(full):
        add(issue("error", "Asks for upvotes or votes",
                  "Vote solicitation breaks Reddit, HN and Product Hunt rules and can get the post removed."))
    m = INCOME.search(full)
    if m:
        add(issue("warn", f'Income or revenue claim: "{m.group(0)}"',
                  "Many communities filter these as spam (r/SideProject blocks \"/day\"), and they read as bait. "
                  "Remove them unless the post is specifically about revenue."))
    if SLASH_PERIOD.search(full) and not any(x.lower().startswith("/") for x in bans):
        add(issue("info", 'Uses "/day" or "/month" style shorthand',
                  "Some communities (r/SideProject) auto-remove posts containing \"/day\". Writing \"per day\" is safer."))
    hype = words_found(full, HYPE)
    if hype:
        add(issue("warn", "Hype words: " + ", ".join(hype),
                  "Launch communities punish marketing language. Say what it does in plain words."))
    tells = words_found(full, AI_TELLS)
    if tells:
        add(issue("warn", "Sounds AI-written: " + ", ".join(tells),
                  "Readers spot these instantly and stop trusting the post. Use plain, specific words."))
    dashes = full.count("—")
    if dashes >= 3:
        add(issue("info", f"{dashes} em dashes", "Heavy em-dash use is a common AI-writing tell. Use commas or periods."))
    caps = [w for w in re.findall(r"\b[A-Z]{4,}\b", title) if w not in {"HTML", "JSON", "YAML", "HTTP", "REST", "SDK", "API", "MCP", "PDF"}]
    if caps:
        add(issue("warn", "ALL-CAPS word in title: " + ", ".join(caps), "Reads as shouting; most mods remove it."))
    if title.count("!") > 0:
        add(issue("info", "Exclamation mark in title", "Calm titles do better on Reddit and HN."))
    emojis = len(EMOJI.findall(full))
    if emojis > 3 and channel in ("reddit", "hn"):
        add(issue("warn", f"{emojis} emoji", "Emoji-heavy posts read as marketing on Reddit and HN."))
    if not re.search(r"\b(I|I'm|I've|my|we|our)\b", body) and channel in ("reddit", "hn"):
        add(issue("warn", "No first person in the body",
                  "Launch posts work when they sound like a person who built something. Say what you made and why."))
    tail = "\n".join(p for p in body.split("\n\n") if p.strip())[-400:]
    if channel in ("reddit", "hn") and "?" not in tail and not re.search(r"feedback|question|curious|would love|what do you|thoughts|ask me", body, re.I):
        add(issue("info", "No ask at the end", "End with a specific question or feedback request to invite comments."))

    # --- channel rules
    c = CHANNELS.get(channel, {})
    if channel == "reddit":
        if len(title) > c["title_max"]:
            add(issue("error", f"Title is {len(title)} characters (Reddit max 300)", "Shorten it."))
        elif len(title) > c["title_soft"]:
            add(issue("info", f"Title is {len(title)} characters", "Titles under ~120 characters are easier to read in feeds."))
        if URL.search(title):
            add(issue("error", "Link in the title", "Put links in the body."))
        if len(URL.findall(body)) > 2:
            add(issue("warn", f"{len(URL.findall(body))} links in the body", "More than 1-2 links looks like spam to filters."))
        if len(body) < 200:
            add(issue("warn", "Body is very short", "Bare link posts get removed or ignored. Explain what it is, why you built it, and ask something."))
    elif channel == "hn":
        if not title.startswith("Show HN: "):
            add(issue("error", 'Title must start with "Show HN: "', 'Format: "Show HN: <Name> – <what it is, plainly>".'))
        if len(title) > c["title_max"]:
            add(issue("error", f"Title is {len(title)} characters (HN max 80)", "HN cuts longer titles."))
        if re.search(r"\b(signup|sign up|waitlist|join the list|early access)\b", full, re.I):
            add(issue("error", "Mentions a signup/waitlist",
                      "Show HN requires something people can try without signing up or giving an email."))
        if hype or emojis:
            add(issue("warn", "Marketing tone on HN", "HN readers flag promotional posts. Be dry and technical."))
        if not re.search(r"\b(built|made|wrote|working on)\b", body, re.I):
            add(issue("info", "Body doesn't say you built it", "Show HN is for your own work; say so and be ready to discuss it."))
    elif channel == "producthunt":
        if len(title) > c["tagline_max"]:
            add(issue("error", f"Tagline is {len(title)} characters (max 60)", "Product Hunt cuts it. Shorten."))
        if len(body) > 0 and len(body.split("\n\n")[0]) > c["desc_max"]:
            add(issue("warn", "Description over 260 characters", "Keep the first paragraph short; details go in the maker comment."))
    elif channel == "x":
        posts = [p.strip() for p in re.split(r"\n-{3,}\n", text.strip()) if p.strip()]
        for i, p in enumerate(posts, 1):
            n = len(re.sub(r"https?://\S+", "x" * 23, p))  # X counts every link as 23 characters
            if n > c["post_max"]:
                add(issue("error", f"Post {i} is {n} characters (max 280)", "Split it or cut words."))
        if posts and URL.search(posts[0]):
            add(issue("info", "Link in the first post", "Posts with links get less reach on X. Put the link in a reply or the last post."))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="draft file, or - for stdin")
    ap.add_argument("--channel", required=True, choices=sorted(CHANNELS))
    ap.add_argument("--ban", action="append", default=[], help="string the community forbids (repeatable)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    res = lint(text, a.channel, a.ban)
    if a.json:
        print(json.dumps(res, indent=2))
    else:
        icon = {"error": "✗", "warn": "!", "info": "·"}
        if not res:
            print("✓ No problems found.")
        for r in res:
            print(f"{icon[r['level']]} {r['title']}\n  {r['detail']}")
    return 1 if any(r["level"] == "error" for r in res) else 0


if __name__ == "__main__":
    sys.exit(main())
