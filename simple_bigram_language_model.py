from collections import defaultdict
import os
import numpy as np
import re

SENT_START = "<s>"
SENT_END = "</s>"

def process_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    tokens = text.split()
    return tokens

def split_sentences(text):
    text = re.sub(r'[.!?]+', '\n', text)
    return [s.strip() for s in text.splitlines() if s.strip()]

def get_syllable_tokens_with_markers(text):
    sentences = split_sentences(text)
    all_tokens = []
    for sent in sentences:
        tokens = process_text(sent)
        if not tokens:
            continue
        all_tokens.append(SENT_START)
        all_tokens.extend(tokens)
        all_tokens.append(SENT_END)
    return all_tokens

bigram_counts = defaultdict(lambda: defaultdict(int))
bigram_probs = {}
vocab = []

def build_bigram_model(tokens):
    bigram_counts.clear()
    for i in range(len(tokens) - 1):
        bigram_counts[tokens[i]][tokens[i+1]] += 1
    bigram_probs.clear()
    for w1, next_words in bigram_counts.items():
        total_count = sum(next_words.values())
        bigram_probs[w1] = {w2: count / total_count for w2, count in next_words.items()}
    vocab = list(set(tokens))
    return bigram_probs, vocab

def sentence_probability(sentence, bigram_probs):
    tokens = process_text(sentence)
    if not tokens:
        return 0.0
    p = 1.0
    prev = SENT_START
    for w in tokens:
        if prev not in bigram_probs or w not in bigram_probs[prev]:
            return 0.0
        p *= bigram_probs[prev][w]
        prev = w
    if prev not in bigram_probs or SENT_END not in bigram_probs[prev]:
        return 0.0
    p *= bigram_probs[prev][SENT_END]
    return p

def generate_sentence(bigram_probs, max_length=50):
    if SENT_START not in bigram_probs:
        raise ValueError("Model has no start token.")
    current = SENT_START
    result = []
    for _ in range(max_length):
        next_words = list(bigram_probs[current].keys())
        probs = np.array(list(bigram_probs[current].values()), dtype=float)
        if not next_words:
            break
        probs = probs / probs.sum()
        current = np.random.choice(next_words, p=probs)
        if current == SENT_END:
            break
        result.append(current)
    return " ".join(result)

if __name__ == "__main__":
    corpus_dir = "corpus"
    all_tokens = []
    for root, _, filenames in os.walk(corpus_dir):
        for name in filenames:
            path = os.path.join(root, name)
            if not os.path.isfile(path):
                continue
            text = None
            for encoding in ("utf-8", "utf-16", "cp1258"):
                try:
                    with open(path, "r", encoding=encoding) as f:
                        text = f.read()
                    break
                except (PermissionError, OSError, UnicodeDecodeError):
                    continue
            if text is None:
                continue
            all_tokens.extend(get_syllable_tokens_with_markers(text))
    bigram_probs, vocab = build_bigram_model(all_tokens)

    test_sentence = "Hôm nay trời đẹp lắm"
    prob = sentence_probability(test_sentence, bigram_probs)
    print(f"Xác suất câu '{test_sentence}': {prob}")

    print("\nMột số câu sinh ra từ mô hình:")
    for i in range(5):
        print(f"  {i+1}. {generate_sentence(bigram_probs)}")
    