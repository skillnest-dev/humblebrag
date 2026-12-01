# humblebrag

**You built it. Now tell people, without getting removed, downvoted or ignored.**

humblebrag is an agent skill that turns the project you just built into launch posts for **Reddit, Show HN, Product Hunt and X**. It reads your repo, checks each community's rules, writes a different post for each place, lints every draft, plans when to post, and helps you reply to comments honestly.

Works with Claude Code, Codex, Cursor, Gemini CLI and any agent that supports Agent Skills.

## Why

Most launch posts die for boring reasons:

- a subreddit rule nobody read (r/SideProject auto-removes posts containing `/day`)
- a title that sounds like an ad, or words that scream "AI wrote this" (*seamless, unlock, elevate, game-changer*)
- a Show HN that breaks the rules (signup walls, quick one-off projects)
- the same text pasted into five subreddits on the same day
- a defensive reply to the first critical comment

humblebrag checks for all of them before you post.

## What you get

Ask your agent: *"help me launch this"* or *"write a Reddit post for this project"*. It produces a `launch-kit.md` with:

1. **Where to post and why**: 2-4 channels picked for where your *users* are, plus honest notes on where not to post.
2. **One draft per channel**, each with a different angle, the right title format and flair, linted against that community's rules.
3. **A schedule**: staggered days, posting windows, and what to do between posts if your account is new.
4. **A reply playbook** for the comments you'll get: "why is this paid?", "Claude could build this in a few prompts", "how is this different from X?", "isn't that insecure?".

Paste a comment later and it drafts a short, honest reply.

### Example

A real draft it wrote for [skill-doctor](https://github.com/skillnest-dev/skill-doctor):

> **I built a skill that tells you why your other Claude Code skills aren't triggering**
>
> I kept hitting the same problem: a skill installs fine, then never runs. No error, nothing in the logs. After indexing about 1,000 public skills for a directory I run, I found the same silent failures over and over...
>
> What's the weirdest reason a skill of yours didn't load? I'd like to add checks for cases I haven't seen.

And what the linter says about a typical first draft:

```
$ python3 scripts/lint_post.py draft.md --channel hn
✗ Asks for upvotes or votes
✗ Title must start with "Show HN: "
✗ Mentions a signup/waitlist
! Income or revenue claim: "Making $3k/month"
! Hype words: revolutionary, supercharge
! Sounds AI-written: elevate, seamless, unlock
```

## Install

**Claude Code** (plugin):

```
/plugin marketplace add skillnest-dev/humblebrag
/plugin install humblebrag@humblebrag
```

**Codex, Cursor, Gemini CLI and others** (via the [skills CLI](https://github.com/vercel-labs/skills)):

```bash
npx skills add skillnest-dev/humblebrag
```

**Manual:** copy `skills/humblebrag/` into your agent's skills folder (for Claude Code: `~/.claude/skills/humblebrag/`).

## The linter on its own

```bash
python3 skills/humblebrag/scripts/lint_post.py draft.md --channel reddit --ban "/day"
```

Channels: `reddit`, `hn`, `producthunt`, `x`. Add `--ban` for any string a community forbids. Exit code 1 on errors. Python 3.8+, no dependencies.

## Principles

humblebrag never invents users, numbers or testimonials, never suggests vote rings or asking for upvotes, never hides that a post is about your own project, and never posts on your behalf without your go-ahead. It nudges you to say when AI helped build the project: readers forgive AI help, not hiding it.

## Related

- [skill-doctor](https://github.com/skillnest-dev/skill-doctor): find out why your skills don't load or trigger.
- [brag](https://github.com/latent-spaces/brag): turns your project into a launch video. Pairs well with humblebrag.
- [SkillNest](https://skillnest.dev): a searchable directory of 1,000+ Claude Code skills.

## License

MIT
