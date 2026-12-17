# Session structure — Session 01 (W1): Intro + Handling text

**Total: 3h** · Teacher planning notes. *No student prep: first session.* (From W2 on, every session opens with a 20' 📖 reading discussion: students post one question on the weekly forum thread the evening before; in class, pick 2-3 — asker asks, random student answers after 30s think/pair, asker comments; random pick without replacement so everyone asks and answers at least once by the end; counts as informal secondary participation, with the graded participation driven by presentations; unpicked questions can be answered substantively on the forum.)
Materials: `notebook0101.ipynb`, `session0102.ipynb` (+ `session0102.py`), `spacy-pipeline.svg`, `trump.py`.

| Time | Block |
|---|---|
| 0:00–0:25 (25') | **Course overview** (`notebook0101`): presentation, skills, prerequisites, evaluation (incl. Ex 2 = written exam), weekly rhythm |
| 0:25–0:45 (20') | **Introductions round** (activity cell in `notebook0101`): backgrounds, expectations; sign-ups for concept presentations |
| 0:45–1:05 (20') | **Ancillaries**: Jupyter, conda env, Colab; environment sanity check; pointers on code organization |
| 1:05–1:15 (10') | ☕ Break -> put it later|
| 1:15–1:40 (25') | **Text as data** (`session0102`): loading a book from a URL, strings, slicing, first counts |
| 1:40–2:05 (25') | **Naive tokenization**: `.split(' ')`, counting with `Counter`, lowercasing, types vs. tokens — and why all of it is too simple |
| 2:05–2:30 (25') | **The NLP pipeline & spaCy**: pipeline figure; stopwords, POS filtering; most common words and nouns |
| 2:30–2:48 (18') | **Excursion: Zipf's law of abbreviation** — rank/frequency plots, log scale (setup for Ex 1) |
| 2:48–2:55 (7') | Own-text activity (Trump tweets fallback, `trump.py`) — start in class, finish at home |
| 2:55–3:00 (5') | **Exercise 1 preview** (cell at the end of `session0102`) + prep for W2 (J&M ch. 2, spaCy 101, presentation sign-ups: regex / BPE / spaCy) |

**After class:** open the forum thread; make sure everyone has a working environment (Colab fallback).
