---
name: humanise-ai-text
description: Rewrite AI-generated or AI-sounding text so it reads like a specific person wrote it. It strips stock phrases, generic structure and even sentence rhythm, and keeps every fact, figure, name, quote and the requested format. Use this whenever the user has a draft from ChatGPT, Claude, Gemini or another AI that sounds robotic, generic or "AI-ish" and wants it humanised, de-AI'd, made natural, more like their own voice, or less like a chatbot. This covers blog posts, emails, LinkedIn posts, cover letters, product copy, newsletters and essays the user owns. Also use it when the user asks how AI detectors judge text, or wants to check a draft for AI tells. If the user's main goal is to get text past an AI detector, this skill still applies, but read the Boundaries section first.
---

# Humanise AI text

Make AI-drafted text read the way a good human writer would have written it for this audience. The rewrite keeps what the text says and changes how it says it.

## What good looks like

The result should be accurate, clear and specific. It should sound like one person talking to the intended reader. It should not sound like a brochure, a press release or a chatbot. Judge the output by whether a sharp editor in that field would be happy to publish it, not by any detector score.

## Boundaries

These come first because they shape every decision below.

- **Keep the substance exactly.** Every fact, figure, name, date, price, code, link, quotation and claim from the original must survive, with the same meaning. Do not add facts, statistics, citations, quotes, anecdotes or opinions the user did not supply. If the piece needs something only the author knows, insert a visible placeholder such as `[one example from your own work]` and tell the user.
- **Aim at writing quality, not detector evasion.** Do not insert typos, invisible characters, odd word choices or rare words to lower a detector score. Detectors are unreliable and flag human writing, especially from non-native writers and formulaic text, so their verdict is not the target. `references/how-detectors-work.md` has the details.
- **Respect disclosure rules.** If the user says the text is for a setting where AI help is banned or must be disclosed (an exam, a course, a journal, a contest), do not help hide AI authorship. Say so in one line, then offer to help with a disclosure line, or with drafting from their own notes.

## Workflow

### 1. Gather what you need

You need the text. Also note, if the user gives them:
- the purpose and audience (a customer email and a Substack post want different voices)
- length or format limits, and any formatting the user wants kept (bullets, headings, a word cap)
- a sample of the author's own writing, if they have one, which is the best guide to voice

If none of these is given, default to a clear, direct, plain-spoken voice suited to the audience. Ask only when the audience or format is unclear and would change the result. Do not run a long interview.

### 2. Write a keep list

Before editing, list every fact, number, name, date, price, code, link, quotation and claim in the original. Check each one against the output at the end. This list is what stops a fluent rewrite from quietly losing a figure.

### 3. Diagnose

Save the draft to a file (or pipe it in) and run the scanner for a baseline:

```bash
python3 /home/user/money/.claude/skills/humanise-ai-text/scripts/scan_tells.py draft.txt
```

Use the skill's own path if the repository lives somewhere else. Add `--json` for machine-readable output. The scanner counts stock phrases, AI vocabulary, "not just X, but Y" constructions, em dashes, repeated sentence openers and sentence-length variety. It is an editing aid, not a detector.

Then read `references/ai-tells.md` for the full catalogue. Note the three or four biggest problems in the draft. These are usually the opener, the closer, the abstract nouns, the uniform rhythm and the stacked hedges.

### 4. Rewrite by meaning

Rewrite paragraph by paragraph. For each one, ask what the writer is actually claiming, then say it plainly, as the author would.

- **Cut the announcements.** Sentences like "It's important to note that…" and "In today's fast-paced world…" make no claim. Delete them and start with the point.
- **Replace abstractions with concrete words.** "Leverage data-driven insights to foster engagement" becomes whatever the writer actually did, in plain verbs.
- **Use the real example.** If the source material has a specific case, number or name, use it. Do not invent one.
- **Take a stance only where the source supports it.** A human voice usually commits to something. Do not invent the author's opinions.
- **Match the rhythm to the content.** Use short sentences for emphasis and longer ones where the idea needs room. Do not make every sentence the same length, and do not force variety that the content does not need.
- **Change the structure where the tells sit.** Collapse a tidy closing summary into a last concrete point. Make a three-item list two items if that is all the content has. Let some paragraphs be one line.
- **Do not synonym-swap.** Replacing words one by one leaves the predictable structure intact and usually reads worse. Rewrite the sentence from its meaning.
- **Keep the voice the audience expects.** An academic piece stays formal and a legal notice stays exact. Humanising means sounding like a skilled writer in that register.
- **Do not over-correct.** One em dash is fine. Contractions suit casual writing and are wrong for a formal report. Removing every instance of a word is not the goal.

### 5. Check

- Go through the keep list. Every item must be present and correct.
- Confirm nothing new has been asserted.
- Respect any word cap. Do not pad the output to look more substantial.
- Re-run the scanner. Expect the stock phrases and clustered vocabulary to drop. If they have not, rewrite those sentences rather than swapping words.
- Read it through once for rhythm, as a reader would. If it still sounds like a brochure, go back to step 4.

### 6. Deliver

Put the rewritten text first, clean and ready to paste. Keep commentary out of the text itself. Then add a short note with at most five bullets:
- the kinds of change made (for example "cut the generic opener, replaced stock phrases, varied sentence length")
- anything the user should verify, such as a figure or a claim you could not confirm from the source
- any placeholders that need the author's own detail

Do not say or imply the text will pass any AI detector.

## Modes

Pick a mode from the request. If unclear, use medium.

- **Light:** keep the structure and most sentences. Fix the tells, the openers and closers, and the stock phrases. Use this for text that is mostly good.
- **Medium (default):** rebuild the weak paragraphs, keep the strong ones, and vary the rhythm throughout.
- **Full rewrite:** keep the keep list and the purpose, and rebuild the prose from the content. Use this for text that reads as generic from start to finish.

## Reference files

- `references/ai-tells.md`: the catalogue of tells and fixes. Read it during step 3 and whenever a pattern is unclear.
- `references/how-detectors-work.md`: research on how detectors score text and how reliable they are. Read it when the user asks about detectors, or when you need to explain why the Boundaries apply.
- `scripts/scan_tells.py`: the diagnosis scanner used in steps 3 and 5.
