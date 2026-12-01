# AI writing tells and human-sounding fixes

A catalogue of patterns that make text read as machine-generated, with a fix for each. Read this while diagnosing a draft.

Use the list as a checklist, not a list of bans. Every pattern below is fine in moderation, and some human writers use them. The problem is clusters: several tells in one paragraph, or the same move repeated throughout. One em dash is fine. Ten in a page of tidy, evenly weighted sentences is a pattern.

## 1. Stock phrases

Phrases that announce a point instead of making it.

| Tell | Why it reads as AI | Fix |
|---|---|---|
| "In today's fast-paced world" / "In an era of…" | Generic scene-setting with no content | Start with the actual subject |
| "It's important to note that" / "It's worth noting" | Announces a point rather than making it | Delete the phrase and state the point |
| "Plays a crucial/pivotal role" | Vague importance | Say what the thing does |
| "A testament to" / "stands as a testament" | Inflated significance | Give the fact and let it carry the weight |
| "Let's dive in" / "Let's explore" | Chatbot-style transition | Delete, or start the section |
| "In conclusion" / "In summary" / "Overall" | Signposts a summary the reader can see coming | Cut, or end on the last real point |
| "I hope this email finds you well" | Stock email opener | Open with the reason for the email |
| "Feel free to reach out" / "Don't hesitate to…" | Filler closer | End with the specific next step, or stop |
| "Rest assured" / "Look no further" / "Game-changer" | Marketing voice | Describe what it does |
| "At the end of the day" | Filler | Delete |

## 2. Overused vocabulary

These words are not banned. They appear far more often in model output than in ordinary human writing, so they are a useful signal when they cluster.

- **Strong signals when clustered:** delve, tapestry, underscore (as a verb), realm, multifaceted, intricate, vibrant, bustling, showcase, embark, pivotal, testament.
- **Weaker signals, check the context:** crucial, robust, seamless, leverage, foster, harness, empower, holistic, paramount, meticulous, synergy, enhance, notably, ultimately, moreover, furthermore, additionally, navigate, landscape, journey.

Fix: swap in the plain word a person would say, or remove the word. "Leverage" becomes "use". "Foster collaboration" becomes "get the two teams talking". Do not swap one buzzword for another.

## 3. Structures

**Rule of three.** Lists of exactly three items, especially adjective triplets ("fast, reliable and scalable"). Real content often has two items or four. Fix: use the number of items the content has, and cut the padding.

**Negative parallelism.** "It's not just X, it's Y" and "not only… but also". Often used to make an ordinary point sound like a discovery. Fix: state Y directly.

**Tidy closer.** A final paragraph that restates the body in a more inspiring voice. Fix: end on a specific fact, a question, a decision or a next step. Or cut the paragraph.

**Even paragraphs.** Every paragraph has the same shape: topic sentence, two supporting sentences, a flourish. Fix: vary length and shape. A one-line paragraph is fine. So is a paragraph that makes its point in the middle.

**Uniform sentences.** Most sentences run 15 to 22 words with the same subject-verb-object shape. Fix: break one long sentence in two, or join two short ones where the idea needs it. Keep a few very short sentences for emphasis. Read the piece aloud and listen for drone.

**Repeated openers.** Many sentences or bullets begin with the same word ("The", "This", "It", "By"). Fix: rewrite the openers, or restructure so the subject comes later.

**Formulaic headers and bolded lead-ins.** Every bullet starts with a bold label followed by a colon. Fix: keep bold only where a reader scans for it. Write bullets as sentences when they are explanations.

## 4. Hedging and generic claims

**Stacked hedges.** "It could potentially be argued that this may, in some cases, help." Fix: pick one qualifier, or state the claim and say how sure you are.

**Generic claims with no anchor.** "Companies are increasingly adopting data-driven strategies." Claims that could appear in any article on the topic. Fix: name the company, the number, the year, the case, or cut the sentence. If the draft has no specifics, flag that for the author. Do not invent them.

**False balance.** Every point is followed by "however" and a caveat, so the writer never commits. Fix: if the source supports a position, take it. Keep the caveat that matters, and drop the rest.

**No stance.** Human writing usually has a view, even a small one ("this is overrated", "I'd skip it"). Fix: add a stance only where the source material supports one, or where the user has given you their view. Do not invent opinions for the author.

## 5. Formatting

- **Em dashes everywhere.** A common tell, but only as a pattern: dashes doing the same job in every paragraph. Fix: change some to commas, full stops or parentheses. Keep the ones that do real work.
- **Emoji and decorative bullets** in prose that wouldn't use them.
- **Title case and headers** on short pieces that a human would write as plain text.
- **Bold on every key term.** Fix: bold only what the reader must not miss.

Do not remove formatting the user asked for. If they want a bulleted LinkedIn post, keep the bullets and fix the wording.

## 6. Voice

- **No first person, no contractions, no "I".** The text reads like a brochure. Fix: use contractions and first person where the author's voice calls for them. Only add first-person claims the author has actually made.
- **No concrete detail.** Every example is hypothetical ("imagine a team that…"). Fix: use the real example from the source material. If none exists, use a placeholder: "[one specific example from your work]".
- **Perfect grammar and no texture.** Human drafts have short fragments, a casual connector ("and", "but" at the start of a sentence), an occasional odd word choice. Use these lightly. Do not add typos or errors to fake a human writer. That is deception about quality, not a voice.

## Things not to "fix"

- **Accurate technical terms** that look formal but are correct. "Latency", "throughput" and "idempotent" are not AI tells.
- **Lists** when the content really is a list.
- **Hedges** that are accurate. "This may vary by region" is fine if it is true.
- **Register** the audience expects. An academic paper should stay formal, and a legal notice should stay exact. Humanising means sounding like a good writer in that register.
- **Facts, names, numbers and quotations.** These must survive the rewrite.

## Caveats

- These markers are indicators, not proof. Human writers use every one of them. Use the list to improve the prose, not as a verdict on who wrote it.
- The vocabulary lists go out of date as models change. Judge by what reads well and what the audience needs.
- Source: most of this catalogue follows the patterns in Wikipedia's "Signs of AI writing" guide (WikiProject AI Cleanup, 2025), as described in press coverage. Confirm exact wording against the page before quoting it.
