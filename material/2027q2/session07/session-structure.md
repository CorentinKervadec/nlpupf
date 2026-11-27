# Session structure — Session 07 (W7): GPT hands-on I — *provisional*

**Total: 3h** · Teacher planning notes. ⚠️ *Provisional: this session is not built yet. Format per course plan: students read and modify existing code (nanoGPT-style, based on Karpathy "Let's build GPT"), NOT a from-scratch reimplementation.*
Before class (students): Karpathy "Let's build GPT" (at least to 1:19); companion notebook for the presentation slots.
Materials (to be authored): a cleaned GPT-2-style training script, config, small dataset; Ex 3 (`ex3.md`/`ex3.pdf` already in folder).

| Time | Block |
|---|---|
| 0:00–0:10 (10') | Recap: stack W3 (attention) + W5 (char-LM) into one architecture |
| 0:10–0:35 (25') | **Student presentations**: companion notebook cells 1–12; self-attention (cells 17–22) — from the Karpathy companion, announce in W6 |
| 0:35–1:10 (35') | **Guided code tour**: repo layout, config, data path; first untrained vs. trained generation run |
| 1:10–1:20 (10') | ☕ Break |
| 1:20–2:00 (40') | **Attention block deep-dive**: map code to the W3 lecture; Q/K/V walkthrough; operator-level reasoning about shapes |
| 2:00–2:40 (40') | **Hands-on in pairs**: modify the attention block (heads, dims)/hyperparameters and observe effects — predictions first, then run |
| 2:40–2:55 (15') | **Ex 3 handout** (open project): format, timeline, group rules; quick brainstorm round |
| 2:55–3:00 (5') | Wrap-up + prep for W8 (finish the video; annotation of the training loop) |
