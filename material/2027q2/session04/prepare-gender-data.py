"""One-time data preparation for notebook0401-gender.ipynb.

Downloads two Universal Dependencies treebanks (Catalan AnCora, French GSD),
extracts noun lemmas together with their grammatical gender, and writes

    data/gender-ca.tsv   columns: lemma, gender (Fem/Masc), count
    data/gender-fr.tsv

Run once, with internet:

    python prepare-gender-data.py

The TSVs are meant to be committed to the repository, so that neither you
nor the students ever need to run this script again.

Gender is taken from the morphological features of NOUN tokens. Only plain
alphabetic lemmas are kept: the task in the notebook is about orthography.
"""

import os
from collections import Counter

TREEBANKS = {
    "ca": [
        "https://raw.githubusercontent.com/UniversalDependencies/UD_Catalan-AnCora/main/ca_ancora-ud-train.conllu",
        "https://raw.githubusercontent.com/UniversalDependencies/UD_Catalan-AnCora/master/ca_ancora-ud-train.conllu",
    ],
    "fr": [
        "https://raw.githubusercontent.com/UniversalDependencies/UD_French-GSD/main/fr_gsd-ud-train.conllu",
        "https://raw.githubusercontent.com/UniversalDependencies/UD_French-GSD/master/fr_gsd-ud-train.conllu",
    ],
}

MIN_COUNT = 3          # a lemma must occur at least this often to be kept
MIN_PURITY = 0.9       # and its gender must be this consistent across tokens


def fetch(urls):
    """Return the first successfully downloaded text."""
    import requests  # deferred: only needed for the one-time download
    for url in urls:
        try:
            r = requests.get(url, timeout=120)
            if r.ok and len(r.text) > 10_000:
                print(f"downloaded {url}")
                return r.text
        except requests.RequestException as e:
            print(f"failed {url}: {e}")
    raise SystemExit("could not download the treebank (internet needed?)")


def extract_noun_genders(conllu_text):
    """Aggregate NOUN lemmas with a Gender feature: lemma -> Counter of genders."""
    lemma_genders = {}
    for line in conllu_text.splitlines():
        if not line or line.startswith("#"):
            continue
        fields = line.split("\t")
        # skip multiword tokens (id like "3-4") and empty nodes (id like "5.1")
        if len(fields) < 6 or "-" in fields[0] or "." in fields[0]:
            continue
        upos, lemma, feats = fields[3], fields[2], fields[5]
        if upos != "NOUN":
            continue
        lemma = lemma.lower()
        if not lemma.isalpha():
            continue  # keep it about plain orthography
        for feat in feats.split("|"):
            if feat in ("Gender=Fem", "Gender=Masc"):
                lemma_genders.setdefault(lemma, Counter())[feat.split("=")[1]] += 1
                break
    return lemma_genders


def write_tsv(lemma_genders, path):
    """Keep frequent, gender-consistent lemmas; write TSV sorted by frequency."""
    kept = []
    for lemma, genders in lemma_genders.items():
        total = sum(genders.values())
        if total < MIN_COUNT:
            continue
        gender, count = genders.most_common(1)[0]
        if count / total < MIN_PURITY:
            continue  # genuinely ambiguous lemma (e.g. 'el/la model')
        kept.append((lemma, gender, total))
    kept.sort(key=lambda row: -row[2])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for lemma, gender, count in kept:
            f.write(f"{lemma}\t{gender}\t{count}\n")
    print(f"wrote {path}: {len(kept)} lemmas "
          f"({sum(1 for _, g, _ in kept if g == 'Fem')} feminine, "
          f"{sum(1 for _, g, _ in kept if g == 'Masc')} masculine)")


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    for lang, urls in TREEBANKS.items():
        write_tsv(extract_noun_genders(fetch(urls)),
                  os.path.join(here, "data", f"gender-{lang}.tsv"))
