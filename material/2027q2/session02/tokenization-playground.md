# Tokenization playground

In this activity you will explore *how* text gets split into units before it reaches a language model, and how different tokenizers make very different decisions on the same text. You will use the interactive **[Tokenizer Playground](https://tokenization-tutorial.github.io/playground/)**, a companion to the EMNLP tutorial "[Tokenization in Large Language Models](https://tokenization-tutorial.github.io/)" ([full materials](https://tokenization-tutorial.github.io/), including [the tutorial paper on the ACL Anthology](https://aclanthology.org/2024.emnlp-tutorial.11/)).

Everything runs in your browser: no installation, no account, and your text stays on your machine. You only need an internet connection when adding a tokenizer (step 2 below).

***

## Part 1: Where does the text split? (about 10 minutes)

Open the playground. The default passage is a short English text ("river trip"). Look at the **Compare the boundaries** section: every colored transition is a split.

1. Compare the **Space-delimited** baseline (this is what `text.split(' ')` did in the last session) with **BPE**. Find at least three places where the two disagree. What kinds of units does the space-split miss that BPE splits?

2. BPE splits some words into several pieces and leaves others whole. What property do you think a word must have for BPE to keep it in one piece?

3. Turn on **Show exact UTF-8 bytes** for the space-split baseline. How many bytes does an `é` or `ñ` take compared to `a`? Why could this matter for counting "characters"?

***

## Part 2: Bring your own tokenizers (about 7 minutes)

The playground is not limited to BPE. In the **Bring your own tokenizer** field, paste the following Hugging Face model IDs, one at a time:

- `gpt2` (a classic BPE vocabulary)
- `bert-base-cased` (WordPiece)
- `t5-small` (Unigram / SentencePiece)

1. For each, look at both the boundaries and the **tokens** count on the *same* passage. Do the three algorithms agree more on certain words than on others? On which ones?

2. Look closely at the *pieces themselves*: you will see markers like BPE's `Ġ` or SentencePiece's `▁`. What do they encode? What does this tell you about the vocabulary-learning process we discussed in class?

3. Enable **Token IDs** and **Decoded text** for one of them. What happens if you decode the pieces one at a time versus all together?

***

## Part 3: The same story around the world (about 7 minutes)

Back in **Choose an example**, switch to the same river-trip draft in other languages: Spanish, German, Turkish, Finnish, then Chinese, Japanese, and Thai. Keep a tokenizer fixed (any from Part 2; or add a multilingual one, e.g. `xlm-roberta-base`) and note the token counts for each language.

1. Rank the languages from most to fewest tokens for the "same" story. Which linguistic properties seem to drive the ranking? (Think about compound words, rich inflection, and writing systems.)

2. Why does the **Space-delimited** baseline fail completely for Chinese, Japanese, and Thai? How does BPE cope instead?

3. Token count is a rough proxy for the computational cost of processing a sentence in a language model. What does your ranking imply for speakers of which languages, or for a genre like song lyrics or tweets?

***

## Part 4: Normalization, revisited (about 6 minutes)

Choose the passage **"A familiar spelling"** first and note the token count of one tokenizer; then switch to **"Two misspellings"**.

1. How many *extra* tokens do the typos cost? Where exactly do the boundaries fall on a misspelled word?

2. In session 01 you normalized text with lowercasing and lemmatization before counting. Look at the passages **"Precomposed accents"** and **"Decomposed accents"** in the playground. Explain, in your own words, why "canonicalization" of Unicode is a form of normalization too, and why a naive tokenizer can treat two *visually identical* strings as different.

3. Based on what you saw today, do you expect Zipf's law to hold for *tokens* the same way it holds for *words* (as in week 1's excursion)? Why / why not? Exercise 1, handed out today, asks you to check exactly this.

***

## If you have time left

The playground also shows *learned patching* methods, such as **BLT**. Try moving the **Entropy threshold** slider: lower thresholds produce more, smaller patches; higher thresholds fewer, larger ones. These methods make the language model itself decide, on the fly, which bytes belong together, instead of fixing a vocabulary in advance. Whether we still need "tokens" at all is an open research question; we will get a first idea of the systems on the other side of the tokenizer in the upcoming sessions.

***

### To hand in

Nothing formal this week: bring your notes and be ready to discuss Parts 1-3. If you want to count toward your participation grade, you can present Part 3's cross-linguistic comparison at the start of the next session (announce on this week's forum on Aula Global, as usual).
