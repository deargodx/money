# How AI text detectors work

Research notes behind the humanise-ai-text skill. Figures are as reported by the cited sources. Vendor claims are marked as vendor claims, and secondary write-ups are marked as such. Check the primary source before quoting an exact number.

## The four families

### 1. Statistical scores: perplexity and burstiness

- **Perplexity** measures how predictable each word is to a reference language model. Lower perplexity means more predictable text. Language models tend to pick high-probability continuations, so their output scores low.
- **Burstiness** measures how much perplexity or sentence length varies across a passage. Human writing tends to alternate short and long sentences and simple and complex ones. Model output tends to be more even. There is no standard threshold for burstiness.
- **The weakness:** any predictable human writing gets flagged. That includes plain vocabulary, formulaic genres, technical boilerplate, and writing in a second language.
- Sources: GPTZero's own explainer at https://gptzero.me/news/perplexity-and-burstiness-what-is-it/ and its help article at https://support.gptzero.me/hc/en-us/articles/15130070230551-How-do-I-interpret-burstiness-or-perplexity

### 2. Zero-shot cross-model scores: Binoculars

- Binoculars (Hans et al., arXiv 2401.12070, Jan 2024) uses two closely related models. An "observer" computes log-perplexity of the text. A "performer" predicts the next tokens, and the observer scores those predictions, which gives the cross-perplexity. The score is the ratio of the two. Dividing by cross-perplexity makes the score less sensitive to the prompt.
- No training on the generating model is needed.
- The paper reports a true-positive rate around 0.9 or higher at a 0.01% false-positive rate on news, creative writing and student essays. These are academic benchmark results, not a real-world guarantee.
- Source: https://arxiv.org/abs/2401.12070

### 3. Trained classifiers

- Commercial tools such as GPTZero, Turnitin, Originality.ai and Copyleaks use fine-tuned transformer classifiers trained on labelled human and AI text. They weigh many features together, so no single statistic decides the result.
- **GPTZero** says it moved from perplexity and burstiness as its core method to a deep-learning architecture. It describes those two measures as one of seven indicators. Third-party write-ups still describe the older method, so treat those as possibly outdated.
- **Turnitin** splits a submission into overlapping segments of roughly five to ten sentences. Each segment gets a probability score. Each sentence inherits the scores of the segments that contain it, and the scores are pooled. The document percentage is the share of sentences classed as AI.
  - Vendor claims: under 1% document-level false positives for documents with over 20% AI writing, with a stated trade-off that it may miss up to about 15% of AI text. Sentence-level false-positive rate of around 4%, per its chief product officer's blog.
  - The FAQ says the model was consolidated into a single architecture in July 2026.
  - I found no independent audit of these figures.
- Source: https://guides.turnitin.com/hc/en-us/articles/28477544839821-Turnitin-s-AI-writing-detection-capabilities-FAQs

### 4. Watermarking (provider-side)

- **Kirchenbauer et al. (2023):** before each token, the generator pseudo-randomly splits the vocabulary into "green" and "red" lists and biases sampling toward green. The detector counts green tokens and computes a z-score against chance. Detection is cheap and needs no model access, but the text must come from a provider that watermarks it.
- **SynthID-Text (Google DeepMind):** uses tournament sampling as a logits processor. The open detector returns watermarked, not watermarked, or uncertain, with tunable thresholds. Google says the watermark survives cropping, editing a few words and mild paraphrasing. Detector confidence drops sharply under thorough rewriting or translation, and watermarking is less effective on factual answers.
- A 2024 black-box study (arXiv 2405.20777) could not find the watermark on one Gemini API model, though it could not test the web version. Results vary by model and version.
- Watermarks cannot identify text from providers that do not watermark.
- Sources: https://arxiv.org/pdf/2301.10226 and https://ai.google.dev/responsible/docs/safeguards/synthid

### 5. Retrieval (a defence, not a detector anyone can run locally)

- Krishna et al. (NeurIPS 2023, arXiv 2303.13408) showed that a paraphraser (DIPPER, 11B parameters) defeats watermarking, GPTZero, DetectGPT and OpenAI's text classifier. The sharpest drop was DetectGPT, from 70.3% to 4.6% true-positive rate at 1% false positives, with little change in meaning.
- Their proposed defence is retrieval: the provider stores what its own API generated and checks candidate texts against that store. It caught 80% to 97% of paraphrased text at a 1% false-positive rate, but only if the provider keeps the database.
- Source: https://arxiv.org/abs/2303.13408

## Reliability and bias

- **Liang et al. (Patterns, 2023), "GPT detectors are biased against non-native English writers":** seven GPT detectors were run on 91 TOEFL essays by non-native writers and 88 essays by US eighth-graders. They were close to perfect on the US essays. They misclassified over half the TOEFL essays as AI, with an average false-positive rate of 61.22%. All seven flagged 18 of the 91 (about 20%), and at least one flagged 89 of 91 (about 98%). The authors link the bias to lower perplexity: simpler vocabulary looks more "AI". Several secondary sources round these figures differently, so check the paper (arXiv 2304.02819) before quoting them.
- **A 2026 preprint, "Style as a Confound" (arXiv 2608.26710), argues** that group comparisons confound topic and style with authorship, and proposes comparing the same documents before and after editing. I did not verify this beyond the abstract.
- **Vendor accuracy claims vary widely.** One secondary review cited 65% to 85% accuracy for popular tools. Treat all such figures as unaudited unless they come from an independent study.
- **Short texts** give unreliable results, and so do texts that have been edited or paraphrased.
- Sources: https://hai.stanford.edu/news/ai-detectors-biased-against-non-native-english-writers and https://arxiv.org/pdf/2304.02819

## What this means for humanising text

1. **Detectors respond to regularity.** Predictable word choices, even sentence lengths, stock transitions and generic phrasing all push scores toward "AI". A good human edit changes these as a side effect: specific nouns, varied sentence length, the author's own word choices, and less filler.
2. **Synonym swapping does not work.** Replacing a word with a synonym usually produces another likely word, and the text often reads worse. Rewrite by meaning: say what the writer is claiming, in plain words a person would use.
3. **Heavy paraphrasing can beat detectors, but it damages accuracy and meaning.** The skill does not aim for that. Detector scores are not the success measure. The success measure is that the text is accurate, clear and sounds like the intended author for its audience.
4. **Human-facing tells are the most useful signal.** Editors have documented stock phrases, overused vocabulary, reflexive em dashes, formulaic structures and hedged generic claims. Wikipedia's guide "Signs of AI writing" (WikiProject AI Cleanup) is the most thorough public catalogue I found. I saw it only through news coverage, not the page itself. These markers are indicators, not proof, and they change as models change. See `ai-tells.md`.
5. **Don't invent a human.** A rewrite that adds fake anecdotes, fake statistics or fake quotes is worse than the original. Use placeholders for anything the author has to supply.

## Sources

- Hans et al., Binoculars: https://arxiv.org/abs/2401.12070
- Krishna et al., Paraphrasing evades detectors: https://arxiv.org/abs/2303.13408
- Kirchenbauer et al., watermarking: https://arxiv.org/pdf/2301.10226
- Google SynthID: https://ai.google.dev/responsible/docs/safeguards/synthid
- Liang et al., GPT detectors biased against non-native writers: https://arxiv.org/pdf/2304.02819 and https://hai.stanford.edu/news/ai-detectors-biased-against-non-native-english-writers
- GPTZero perplexity and burstiness: https://gptzero.me/news/perplexity-and-burstiness-what-is-it/ and https://support.gptzero.me/hc/en-us/articles/15130070230551-How-do-I-interpret-burstiness-or-perplexity
- Turnitin AI writing detection FAQ: https://guides.turnitin.com/hc/en-us/articles/28477544839821-Turnitin-s-AI-writing-detection-capabilities-FAQs
- Turnitin segment method and false-positive discussion: https://turnitin.com/blog/understanding-false-positives-within-our-ai-writing-detection-capabilities.html
- Wikipedia "Signs of AI writing" (via coverage): https://techcrunch.com/2025/11/20/the-best-guide-to-spotting-ai-writing-comes-from-wikipedia/
