# Session structure — Session 08 (W8): GPT hands-on II — *provisional*

**Total: 3h** · Teacher planning notes. ⚠️ *Provisional: continuation of W7; training loop, decoding, and experiments.*
Before class (students): finish the Karpathy video; annotate the training-loop section of the code.
Materials: same codebase as W7; training/decoding exercises (to be authored).

| Time | Block |
|---|---|
| 0:00–0:20 (20') | 📖 **Reading discussion** (prep: rest of the Karpathy video + training-loop annotation). Reading-question round first: 2-3 questions picked from the forum; the asker asks, a random student answers after 30s think/pair, the asker comments. Then open questions. Check understanding: (1) What happens in *one* step of the training loop, in order? (2) What does the optimizer do with the gradients — and what would go wrong without it? (3) How does temperature change what the model generates? (4) What would you change to train longer or better? |
| 0:20–0:30 (10') | Results show-and-tell: what changed in W7's models |
| 0:30–1:05 (35') | **Training loop**: steps, loss curve reading (W2 statistics callback), learning rate, how long is "trained" |
| 1:05–1:15 (10') | ☕ Break |
| 1:15–1:40 (25') | **Decoding**: greedy vs. sampling, temperature, top-k; live generation comparisons |
| 1:40–2:25 (45') | **Hands-on**: run longer trainings (start in class, results next session), decoding experiments, measure the effect of one systematic change |
| 2:25–2:45 (20') | **Discussion**: scaling and cost intuition; optional presentations (LLM/prompting topics from the 2026 materials can slot here, e.g. stochastic parrots) |
| 2:45–3:00 (15') | **Ex 3 project time**: supervised group work on proposals + feedback rounds; prep for W9 (submit questions for the recap in advance) |
