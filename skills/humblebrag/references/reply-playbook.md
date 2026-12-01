# Replying to comments

The comments decide how a launch goes. Readers judge the builder by the replies more than by the post. Principles:

1. **Concede what's true, first sentence.** "Fair point" or "You're right" followed by the actual answer. Never argue with a correct criticism.
2. **Be specific.** Numbers, file names, the exact trade-off. Vague replies read as evasive.
3. **Short.** 2-5 sentences. No walls of text, no marketing.
4. **Thank people for bug reports and fix fast.** "Fixed in 1.0.2, thanks" is the best reply there is.
5. **Never fake anything:** no sockpuppet accounts, no invented users or numbers.
6. **Hostile or low-effort comments:** one calm reply or none. Don't get pulled into a fight.

## Patterns

**"Why is this paid?" / "Claude could build this in a few prompts."**
Concede, then explain the part that took real work and what the free tier covers.
> Fair, and a lot of it was built with Claude. The first version took an evening; handling <the hard edge case> took much longer. That's why there's a free tier: if <free limit> covers you, you never pay.

**"How is this different from <competitor>?"**
Name one or two concrete differences; say where the competitor is better.
> <Competitor> is great for <their strength>. This one focuses on <your difference>, e.g. <concrete example>. If you need <their strength>, stick with them.

**"Isn't that easy to bypass / insecure?"**
Admit the limitation, explain the trade-off you chose and why.
> Yep, <limitation>. I chose that because <reason>; at <price/scale> it wasn't worth <cost of the alternative>.

**"Does it do <feature>?"**
If no: say no, ask about their use case. If it's a good idea: say you'll look at it, and follow up in the thread if you ship it.

**Bug report**
> Thanks, reproduced it: <cause>. Fixed in <version>, should reach you within a day.

**Praise**
A short thank-you plus something useful (a tip, what's coming next). Don't over-thank.

**Someone reposts or shares it**
Nothing to do. Engage in your own thread.

## Writing the reply

- Match the commenter's language and length.
- Read the post and the whole comment before replying; quote back the exact point you're answering if the thread is long.
- Run the reply through the linter too (`--channel reddit`) to catch hype and AI-tell words.
- Draft in English unless the community uses another language. If the user writes in another language, explain the reply to them in their language.
