---
output:
  pdf_document: default
  html_document: default
urlcolor: blue
---
# Exercise 1: Tokenizers across languages

Handout: week 2, after the tokenization session. Due: week 4, as announced on Aula Global. This exercise counts 25% toward your final grade. The report counts for 80% of your grade for this exercise; see the note on follow-up questions below for the remaining 20%.

Language models never see words, they see tokens. In this exercise you investigate how fairly different tokenizers divide up different languages: which languages can be expressed economically, and which are fragmented into many small pieces.

## General task

Compare how several real tokenizers treat the same set of languages, and quantify the differences.

1. **Choose five languages.** Minimally: English; your strongest other language, if it is not English; one language with rich morphology (e.g., Turkish, Finnish, Inuktitut); one written in a non-Latin script (e.g., Greek, Arabic, Chinese, Korean); and one free choice. Briefly justify your choices.
2. **Choose a comparable short text in each language** (roughly 500-1000 words). A convenient near-parallel corpus is the Universal Declaration of Human Rights, translated into 500+ languages; Wikipedia lead paragraphs also work. Keep the text type constant across languages.
3. **Tokenize each text with at least three tokenizers:** `gpt2`, `bert-base-uncased`, and `xlm-roberta-base` (the same three you explored in class, `notebook0204-tokenization.ipynb`). If one of your languages has a language-specific tokenizer on Hugging Face, add it as a fourth.
4. **Measure, for each language and tokenizer:**
   * *Fertility:* the average number of tokens per word;
   * *Compression:* the average number of characters per token;
   * *Fragmentation:* the share of words that are split into two or more tokens;
   * *Vocabulary usage:* the number of distinct tokens the text uses, as a share of the tokenizer's full vocabulary size.
5. **Relate fragmentation to word frequency.** Do frequent words tend to stay whole while rare words fall apart? If so, you have found Zipf's law operating at the tokenizer level. Relate your findings to what you know about how BPE vocabularies are learned.

You are free to add further measures that you find informative (e.g., the share of single-character tokens, or how much of each text is out-of-vocabulary for a given tokenizer).

***

The report should be a PDF document; no longer than 2 pages. It should include the sections described below. The 2-page limit does not include references (optional); supplementary material (optional); and the list of contributions (only if working in groups).

After the report has been evaluated, you will be asked to answer 2-3 short questions on it. This counts for the outstanding 20% of your grade for this exercise. Even if working in groups, everyone is expected to understand their report fully and be able to answer any questions about it.

***

### Material and methods (20%)
Describe your languages and why you chose them; your texts (where from, why comparable); your tokenizers and why they are a sensible comparison set; and how you measured. Be explicit about what counts as a "word" in each language: this is trivial for some languages and genuinely hard for others (what is the unit of analysis in a script without spaces?). Explain how you tokenized the data.

### Results (40%)
Your main results. Which tokenizer treats which languages most economically, and which languages get fragmented the most, and why? How does fertility vary across languages for the same tokenizer, and across tokenizers for the same language? What do you find for fragmentation and word frequency (task 5)? Were your expectations met? Do you think your results would generalize to other text types, languages, or tokenizers? Why (not)? Discuss limitations of your data and methods.

### Code (20%: 15% replicability/5% clarity)
Make your code publicly available (hosted on, e.g., [OSF](https://osf.io/) or [github](https://github.com/)). Remember to extensively comment it. Mention the dependencies that need to be fulfilled to run the code.

### List of contributions (unlimited space / only if working in groups)
Who did what in your group. You can use the [CRediT](https://credit.niso.org/) system or a variant thereof.
