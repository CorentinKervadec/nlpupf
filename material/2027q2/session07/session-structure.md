# Session structure — Session 07 (W7): GPT hands-on I — *provisional*

**Total: 3h** · Teacher planning notes. ⚠️ *Provisional: this session is not built yet. Format per course plan: students read and modify existing code (nanoGPT-style, based on Karpathy "Let's build GPT"), NOT a from-scratch reimplementation.*
Before class (students): Karpathy "Let's build GPT" (at least to 1:19); companion notebook for the presentation slots.
Materials (to be authored): a cleaned GPT-2-style training script, config, small dataset; Ex 3 (`ex3.md`/`ex3.pdf` already in folder).

| Time | Block |
|---|---|
| 0:00–0:20 (20') | 📖 **Reading discussion** (prep: Karpathy "Let's build GPT" ≥ 1:19). Reading-question round first: 2-3 questions picked from the forum; the asker asks, a random student answers after 30s think/pair, the asker comments. Then open questions — expect a lot; the video is dense. Check understanding: (1) Name the main components of the architecture built in the video. (2) What do queries, keys, and values each do in self-attention? (3) How does the model differ from the character-level LM you built in W5? (4) What did you *not* follow in the video, and where did you stop? |
| 0:20–0:45 (25') | **Student presentations**: companion notebook cells 1–12; self-attention (cells 17–22) — from the Karpathy companion, announce in W6 |
| 0:45–1:20 (35') | **Guided code tour**: repo layout, config, data path; first untrained vs. trained generation run |
| 1:20–1:30 (10') | ☕ Break |
| 1:30–2:10 (40') | **Attention block deep-dive**: map code to the W3 lecture; Q/K/V walkthrough; operator-level reasoning about shapes |
| 2:10–2:50 (40') | **Hands-on in pairs**: modify the attention block (heads, dims)/hyperparameters and observe effects — predictions first, then run |
| 2:50–3:00 (10') | **Ex 3 handout** (open project): format, timeline, group rules; quick brainstorm round + prep for W8 (finish the video; annotate the training loop) |
