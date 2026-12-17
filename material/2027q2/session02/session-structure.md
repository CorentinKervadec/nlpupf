# Session structure — Session 02 (W2): Tokenization + normalization

**Total: 3h** · Teacher planning notes.
Before class (students): J&M ch. 2 "Words and Tokens"; spaCy 101; interactive spaCy course ch. 1, §§1–4; handling-text exercises partially attempted.
Materials: `notebook0201-regex.ipynb`, `notebook0204-tokenization.ipynb` (HF exploration + BPE from scratch; needs `transformers`, already in `environment.yml`), `session0202-spaCyIntro.ipynb`, `tokenization-playground.md` (in-class activity), `handling-text-exercises.ipynb`, solutions `s02a01.py`/`s02a1to3.py`, `ex1.md`/`ex1.pdf` (handed out).

| Time | Block |
|---|---|
| 0:00–0:20 (20') | 📖 **Reading discussion** (prep from W1's next-session). Reading-question round first: 2-3 questions picked from the forum; the asker asks, a random student answers after 30s think/pair, the asker comments. Then open questions on J&M ch. 2, spaCy 101, and the interactive course. Then check understanding: (1) What is the difference between a *type* and a *token* — and which of the two did you count in week 1's Odyssey activity? (2) Why is splitting on spaces not enough, and what problem does BPE address? (3) What are the stages of the spaCy pipeline, and what happens between raw text and, say, named entities? (4) What did the interactive course cover that you did not expect an NLP library to do? |
| 0:20–0:40 (20') | **Student presentations**: regular expressions · BPE · spaCy tour (3 slots, whoever signed up) |
| 0:40–0:55 (15') | **Regex core intro** (`notebook0201-regex`, first half): `findall`/`sub`, greedy vs. lazy, escaping > Nora can do it|
| 0:55–1:05 (10') | ☕ Break |
| 1:05–1:25 (20') | **HF tokenizer exploration** (`notebook0204`, "Real tokenizers in the wild"): vocab-file activity (gpt2 / bert-base-uncased / xlm-roberta-base); `AutoTokenizer`; the `Ġ` units; fragility + non-bijectivity demos |
| 1:25–1:35 (10') | **BPE pseudocode** (whiteboard, pairs, then compare): invent the algorithm before seeing it, no Python needed |
| 1:35–1:45 (10') | **Algorithm steps + the hidden step**: step-by-step reveal; word-boundary discussion (human pre-tokenization rules; live look at the playground's pre-tokenization view, regex-based; GPT-2's byte-level way out) |
| 1:45–2:10 (25') | **BPE mechanics** (`notebook0204`): river demo, `merge_pair` activity, solution walk-through + fading task (e.g. merge only the first occurrence) |
| 2:10–2:30 (20') | **Real text + our own tokenizer** (same notebook): Austen via Gutenberg, `train_bpe`, inspect merges, `tokenize`, compression stats, merge-count sweep ("how many merges is a good number?", fertility → Ex 1); token count as compute (cost/energy; low-resource languages pay most, bar-chart demo) |
| 2:30–2:40 (10') | **spaCy intro** (`session0202`): fill-in-the-blanks cells; blank pipelines; `spacy.blank("de")` and the German lesson — rule-based vs. learned tokenizers |
| 2:40–2:55 (15') | **Tokenization playground** (`tokenization-playground.md`): guided activity (parts 3–4 finish at home) |
| 2:55–3:00 (5') | **Wrap-up** + **Ex 1 handout** (tokenizers across languages, due W4) + homework + exit ticket (one thing learned / one open question → forum thread) |

**Homework:** see `next-session.md` (this week's real homework: reading and presentation prep for W3). In-class leftovers ("to go further" in the notebook): Biden-speech regex practice (`notebook0201-regex`, second half) · playground parts 3–4. **Ex 1 handed out today** (tokenizers across languages, due W4; date on Aula Global).
**Note:** the statistics refresher (`session0203-stats.ipynb`, still in this folder) moved to W4, folded into W4's math refresher block.
**Flexible buffer:** if the reading discussion runs short, give the time to the presentations; if it runs long, trim the playground.
