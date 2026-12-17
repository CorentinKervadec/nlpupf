# Session structure — Session 05 (W5): Character-level language models

**Total: 3h** · Teacher planning notes.
Before class (students): Karpathy backprop episode; skim the char-LM notebook.
Materials: `session06-01-char-level-lms.ipynb`, `bengioetal.png`; **Ex 2 = written conceptual exam** (next week, W6) — announcement slot below.

| Time | Block |
|---|---|
| 0:00–0:20 (20') | 📖 **Reading discussion** (prep: Karpathy backprop episode). Reading-question round first: 2-3 questions picked from the forum; the asker asks, a random student answers after 30s think/pair, the asker comments. Then open questions. Check understanding: (1) What does the backward pass compute, in your own words? (2) What does the learning rate control, and what happens when it is too large or too small? (3) What is a batch, and why do we train on batches rather than the whole data at once? (4) Where does the hand-written backprop in the video differ from calling `.backward()` in PyTorch? |
| 0:20–0:40 (20') | **Student presentations** (topics set in W4 prep) |
| 0:40–1:00 (20') | 🗺️ **Overview: everything so far, integrated.** One screen per week, each framed as one component of the language model we build today: W1 handling text (data, spaCy pipeline), W2 tokenization (choosing the units; fertility and compute), W3 counting (n-grams, sparsity, perplexity; the count table becoming embeddings), W4 neural networks (autograd, training, overfitting, induction bias). Close with the integration picture: units in → embeddings → network → next-unit probabilities, evaluated by perplexity. Every later block should point back to this map. (TA suggestion, Dec 2026.) |
| 1:00–1:20 (20') | **From counts to embeddings**: char-level LMs, the Bengio et al. setup (figure in folder), training data as (context → next char). Now explicitly the integration: which component each week's material became. |
| 1:20–1:30 (10') | ☕ Break |
| 1:30–2:15 (45') | **Hands-on** (`session06-01`): train, sample, read the loss curve (statistics from W2 pays off); tweak hyperparameters |
| 2:15–2:33 (18') | **Discussion:** what did it learn, what can/can't it do; segue to "the real GPT has all of this stacked" |
| 2:33–2:50 (17') | **Ex 2 announcement**: written exam in W6 (1h30, at the start of the session; Nora prepares it); scope: weeks 1–5, drawn from the exam-key-concepts boxes. **Format (agreed with TA):** multiple-choice questions; one task broken down into steps to solve; a code excerpt students must comment. Show one sample of each format. |
| 2:50–3:00 (10') | Wrap-up + prep for W6 (Human-in-the-Loop ML ch. 1; install activity repo; sign-ups: active/transfer learning) |

**Buffer:** sampling experiments are self-pacing; early finishers compare contexts of different sizes and length effects.

**Notes**
- The 20' overview block is the TA's request to present "everything learned so far" before integrating it into language modelling. If time runs short, compress the overview-block walkthrough of W1/W2 (still fresh in recent memory) rather than the integration picture.
- No dedicated slide deck yet: the overview can be run from the week notebooks' wrap-up sections, or built as a small deck later.
