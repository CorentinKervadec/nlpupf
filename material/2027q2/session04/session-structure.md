# Session structure — Session 04 (W4): Neural networks

**Total: 3h** · Teacher planning notes. *(Replaces the old session-structure.txt; its content is folded in.)*
Before class (students): Karpathy Zero to Hero lectures 1–3; `pip install spacy && python -m spacy download ca_core_news_md` (the impossible-task demo needs its vectors).
Materials: `notebook0401-gender.ipynb` (2027 hands-on: grammatical gender from orthography), `neural linear regression.ipynb` (build-the-engine-by-hand intro), `session0203-stats.ipynb` (statistics refresher; lives in `session02/`), `nn-overview.pdf` (visual support for the regression block, no longer a standalone lecture), `brain.jpg`, `prepare-gender-data.py` + committed `data/gender-ca.tsv`, `data/gender-fr.tsv` (students never run the script), guest presentation `project_presentation_jeanne.pdf` (if scheduled).

| Time | Block |
|---|---|
| 0:00–0:20 (20') | 📖 **Reading discussion** (prep: Karpathy Zero to Hero 1–3). Reading-question round first: 2-3 questions picked from the forum; the asker asks, a random student answers after 30s think/pair, the asker comments. Then open questions — expect the backprop episodes to generate the most. Check understanding: (1) What does a loss function measure, and why do we need one? (2) What does the backward pass actually compute? (3) What did `micrograd` make you realize about PyTorch and similar frameworks? (4) Which part of the videos was hardest, and why? |
| 0:20–0:40 (20') | **Student presentations** (topics set in W3 prep; Karpathy-related slots work well here) + guest slot if scheduled |
| 0:40–1:05 (25') | **Math refresher**: statistics (`session0203-stats.ipynb`, moved here from W2: mean/median/variance/std, correlation, simulation) + matrix & vector multiplication in numpy |
| 1:05–1:15 (10') | ☕ Break |
| 1:15–1:50 (35') | **Hands-on: neural linear regression** (`neural linear regression.ipynb`): build the micrograd-style engine by hand (`Value`, `Neuron`, backward pass), train on the polite data. Keep `nn-overview.pdf` slides on screen as visual support (neurons, layers, activations, loss, gradient descent). This block must precede `notebook0401-gender.ipynb`, which references it when moving from our own `Value` to real PyTorch. |
| 1:50–2:15 (25') | **Hands-on part 2: gender from Catalan** (`notebook0401-gender.ipynb` §1–4): the task and the data, majority and "-a rule" baselines, autograd in PyTorch (we already built it by hand), first training run with train/validation/test discipline, then the **hyperparameter search activity** (students vary embedding dim, hidden size, learning rate; report on the validation set, touch the test set once) |
| 2:15–2:25 (10') | **SGD and noise** (§5): full-batch vs mini-batch loss curves — why noise in the updates is a feature (exploration, implicit regularization), not just a cheaper approximation |
| 2:25–2:40 (15') | **The impossible task** (§6): predict word length from frozen spaCy embeddings; a big network memorizes, a small one cannot — overfitting as capacity, read off the curves |
| 2:40–2:52 (12') | **Fine-tuning Catalan → French** (§7): continue-training the Catalan net vs learning French gender from scratch; then the **inductive-bias table** (§8): window MLP vs bag MLP vs RNN vs attention, and why architecture = assumptions. Foreshadows W5 and W7–8. |
| 2:52–3:00 (8') | Wrap-up; prep for W5 (Karpathy backprop episode; sign-ups) |

**Notes and warnings**
- **The timetable is deliberately overfull.** Decide trims before the session; the natural candidates are the math refresher (hand it out as pre-work if the cohort is strong), the regression block (shorten by giving the `Value` class pre-built), and the SGD noise demo (§5 is self-contained and can be skipped). The induction-bias table is the one block not to cut.
- `neural linear regression.ipynb` is 2026 material that has not been re-verified since the move off R-magic cells; run it top-to-bottom before class.
- Run `prepare-gender-data.py` once (needs internet; parses UD Catalan and French treebanks) and commit the two TSVs, so students never depend on the script. If the TSVs are missing, `notebook0401-gender.ipynb` falls back to a built-in 48-word sample: fine for the mechanics, not for the hyperparameter activity.
- Karpathy-savvy students who finish early: point them at the hyperparameter grid, or at freezing vs fine-tuning the embedding layer in §7.
