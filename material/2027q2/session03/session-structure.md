# Session structure — Session 03 (W3): Language models by counting

**Total: 3h** · Teacher planning notes.
Before class (students): to be fixed in the W2 next-session rewrite (suggestion: J&M ch. 3 "N-gram Language Models"; skim the vector-semantics chapter). Ask students to run `notebook0402-embeddings.ipynb` top-to-bottom at home before the session, including the `spacy[transformers]` model download, so no class time is spent installing.
Materials: `notebook0301-ngrams.ipynb` (new), `notebook0402-embeddings.ipynb`, "Word embeddings. A brief introduction.pdf".

| Time | Block |
|---|---|
| 0:00–0:20 (20') | 📖 **Reading discussion** (prep from W2's next-session). Reading-question round first: 2-3 questions picked from the forum; the asker asks, a randomly picked classmate answers after 30s think/pair, the asker comments. Then open questions. Check understanding: (1) What does an n-gram language model condition its prediction on? (2) What happens when a context was never seen in training, and why does that make smoothing necessary? (3) What is the distributional hypothesis, and how does it justify word embeddings? (4) *Predict before the session:* could you build an n-gram model with the counting tools from weeks 1-2? |
| 0:20–0:40 (20') | 🎤 **Presentations** |
| 0:40–1:15 (35') | **Bigram language model from scratch** (`notebook0301` §1-2): unigram vs. bigram, conditional probabilities from counts, generation by sampling, discussion of local vs. long-range failures |
| 1:15–1:40 (25') | **More context, and the wall** (§3-4): n-grams and the memorization effect; sparsity quantified on held-out data; the zero-probability crash; smoothing; perplexity (incl. the alpha=1 experiment) |
| 1:40–1:50 (10') | ☕ Break |
| 1:50–2:05 (15') | **Does the unit choice matter?** (§5): words vs. subwords on the same 12k-word slice; the fertility trade-off; ties to Exercise 1 |
| 2:05–2:20 (15') | **From counts to embeddings** (§6): distributional profiles, Firth/Harris, compression of the co-occurrence table (PPMI + factorization, word2vec) |
| 2:20–2:45 (25') | **Embeddings lab** (`notebook0402`): similarity as geometry, nearest neighbours, mean vectors; contextualized embeddings via `spacy[transformers]` (models pre-downloaded before class) |
| 2:45–2:55 (10') | **Preview: from counting to computing** (§7): vectors + a learned function; RNN vs. attention, intuition only; the comparison table; motivation for weeks 4-5 |
| 2:55–3:00 (5') | Wrap-up + homework (next-session handout) |

**Notes.** `notebook0301-ngrams.ipynb` is new this year (2027). `notebook0401-transformers` is retired from this session; decide when building week 6 whether to transplant its bias/multilingual discussion there. Check that notebook0402 still runs (the transformer model download is the risky part). W2's `next-session.md` must assign the readings + presentation topics for this session.
