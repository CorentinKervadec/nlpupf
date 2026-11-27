# Session structure — Session 02 (W2): Tokenization + normalization

**Total: 3h** · Teacher planning notes.
Before class (students): J&M ch. 2 "Words and Tokens"; spaCy 101; interactive spaCy course ch. 1, §§1–4; handling-text exercises partially attempted.
Materials: `notebook0201-regex.ipynb`, `notebook0204-tokenization.ipynb` (BPE lecture), `session0202-spaCyIntro.ipynb`, `session0203-stats.ipynb`, `tokenization-playground.md` (in-class activity), `handling-text-exercises.ipynb`, solutions `s02a01.py`/`s02a1to3.py`.

| Time | Block |
|---|---|
| 0:00–0:05 (5') | Recap of W1 + admin (Ex 1 timeline reminders) |
| 0:05–0:30 (25') | **Student presentations**: regular expressions · BPE · spaCy tour (3 slots, whoever signed up) |
| 0:30–0:50 (20') | **Regex core intro** (`notebook0201-regex`, first half): `findall`/`sub`, greedy vs. lazy, escaping — Biden-speech practice is **homework** |
| 0:50–1:20 (30') | **Tokenization & BPE lecture** (`notebook0204-tokenization`): why spaces fail → what a token should be → the BPE algorithm walkthrough |
| 1:20–1:30 (10') | ☕ Break |
| 1:30–2:00 (30') | **BPE hands-on** (same notebook): implement `merge_pair`, run the training loop, encode unseen words, discussion |
| 2:00–2:15 (15') | **spaCy intro** (`session0202`): fill-in-the-blanks cells; blank pipelines; `spacy.blank("de")` and the German lesson — rule-based vs. learned tokenizers |
| 2:15–2:30 (15') | **Statistics refresher** (`session0203-stats`): mean/median/variance/std, correlation, simulation — foundation for W4–W5 |
| 2:30–2:50 (20') | **Tokenization playground** (`tokenization-playground.md`): guided activity (parts 3–4 can finish at home) |
| 2:50–3:00 (10') | **Handling-text exercises** kickoff (homework) + wrap-up + prep for W3 |

**Homework:** Biden-speech regex practice (`notebook0201-regex`, second half) · playground parts 3–4 · handling-text exercises.
**Flexible buffer:** if presentations run short, extend the playground; if they overrun, the stats refresher can move to W4's opening (it bridges into neural networks anyway).
