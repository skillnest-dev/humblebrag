# Channel rules and what works

Rules change and every subreddit has its own. Always fetch the current rules (see "Reddit" below) and treat this file as defaults.

## Reddit

**Fetch the rules first.** For each subreddit:

- `https://www.reddit.com/r/<sub>/about/rules.json` (the `rules` array: `short_name`, `description`)
- `https://www.reddit.com/r/<sub>/about.json` (`data.public_description`, `data.description`, `data.submit_text`)

If fetching fails (Reddit often blocks bots), ask the user to paste the sidebar rules. Pass anything the rules forbid to the linter with `--ban`.

**Common rules that remove posts:**
- Self-promotion limits. Many subs follow a rough "1 in 10" norm: most of an account's activity should not be self-promotion. A brand-new account that only posts its own links gets filtered.
- Specific strings auto-removed by AutoModerator (r/SideProject removes posts containing "/day").
- Required flair (Showcase, Project, Self-promotion, Feedback). Tell the user which flair to pick.
- Weekly self-promo threads only (some subs forbid standalone promo posts).
- No link-only posts; a text body is expected.

**What works:**
- Title = what it is + the interesting angle, in plain words. Patterns that work:
  - "I built X because Y" ("I built a screenshot tool because AI chats can't read long pages")
  - "X: <specific result>" ("I indexed 1,000 Claude Code skills, here's what the top ones have in common")
  - A real number from the work, not revenue.
- Body: 3 short parts. (1) the problem in one or two sentences, from your own experience; (2) what you built and the 2-4 decisions that make it different; (3) a specific question. Link once, near the end.
- Say honestly that AI helped build it, if it did. Getting caught hiding it costs more than saying it.
- Pick subs where the *users* are, not only where builders are: a VS Code extension does better in r/vscode than in r/SideProject.
- Post when the sub's core audience is awake. For US-heavy subs, weekday mornings US Eastern time are a safe default.
- Reply to every comment in the first 1-2 hours; early discussion is what pushes a post up.
- Don't post the same text to several subs the same day. Stagger by 2-3 days and change the angle.

## Hacker News (Show HN)

Official rules (news.ycombinator.com/showhn.html):
- Must be something people can try: runnable, or a hardware video, or a sample chapter.
- Your own non-trivial work that you can discuss in the thread.
- Easy to try without signing up or giving an email.
- Not allowed: blog posts, sign-up pages, newsletters, lists, landing pages, fundraisers, minor version updates, and quickly generated one-off projects.
- Title starts with "Show HN". Don't ask friends to upvote or comment.

**What works:**
- Title: `Show HN: <Name> – <what it does, flatly>`, at most 80 characters. No adjectives.
- First comment from the author: why you built it, how it works technically, what's rough, what you want feedback on.
- Be ready for blunt technical questions; answer with specifics, concede weak points.
- If the project was generated quickly with AI and is small, say so plainly or don't submit it to Show HN: the rules exclude quick one-offs.

## Product Hunt

- Tagline: at most 60 characters, says what it is ("Full-page screenshots AI chats can read").
- Description: about 260 characters; the first sentence carries the value.
- Maker comment (first comment): the story, who it's for, what's free, what's next, and a question.
- Gallery: 3-5 images; the first one must explain the product without text around it.
- Don't ask for upvotes (against PH guidelines); ask people to check it out and give feedback.
- Launch days restart at 12:01 a.m. Pacific time; launching then gives the full 24 hours.

## X (Twitter)

- Thread of 3-6 posts. Post 1 = the hook: the problem or a surprising result, plus a visual (GIF or screenshot).
- Posts with links get less reach; put the link in the last post or a reply.
- Each post stands alone and stays under 280 characters (a link counts as 23).
- Tag tools you build on only if relevant; don't tag big accounts asking for retweets.

## Directories and lists (slow but durable)

- awesome-lists on GitHub: read CONTRIBUTING; most require a minimum age or stars and one item per PR.
- AlternativeTo, Chrome Web Store, VS Code Marketplace, npm: these are search engines; the listing's first sentence is the SEO.
