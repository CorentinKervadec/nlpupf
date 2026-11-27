# Session structure — Session 05 (W5): Character-level language models

**Total: 3h** · Teacher planning notes.
Before class (students): Karpathy backprop episode; skim the char-LM notebook.
Materials: `session06-01-char-level-lms.ipynb`, `bengioetal.png`; **Ex 2 = written conceptual exam** (next week, W6) — announcement slot below.

| Time | Block |
|---|---|
| 0:00–0:05 (5') | Recap of W4 (what a network learned on toy data) |
| 0:05–0:25 (20') | **Student presentations** (topics set in W4 prep) |
| 0:25–1:05 (40') | **From counts to embeddings**: char-level LMs, the Bengio et al. setup (figure in folder), training data as (context → next char) |
| 1:05–1:15 (10') | ☕ Break |
| 1:15–2:00 (45') | **Hands-on** (`session06-01`): train, sample, read the loss curve (statistics from W2 pays off); tweak hyperparameters |
| 2:00–2:20 (20') | **Discussion:** what did it learn, what can/can't it do; segue to "the real GPT has all of this stacked" |
| 2:20–2:48 (28') | **Ex 2 announcement**: written exam in W6; format, conceptual scope (weeks 1–5), sample question style |
| 2:48–3:00 (12') | Wrap-up + prep for W6 (Human-in-the-Loop ML ch. 1; install activity repo; sign-ups: active/transfer learning) |

**Buffer:** sampling experiments are self-pacing; early finishers compare contexts of different sizes and length effects.
