import random

def load_corpus(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read().lower()
    return text.split()

def build_markov_chain(words):
    model = {}
    for i in range(len(words) - 1):
        current_word = words[i]
        next_word = words[i + 1]
        if current_word not in model:
            model[current_word] = []
        model[current_word].append(next_word)
    return model

def generate_text(model, start_word, length=20):
    current_word = start_word
    generated_text = [current_word]

    for _ in range(length):
        next_words = model.get(current_word)
        if not next_words:
            break
        current_word = random.choice(next_words)
        generated_text.append(current_word)

    return " ".join(generated_text)

if __name__ == "__main__":
    corpus = load_corpus("data/corpus.txt")
    markov_model = build_markov_chain(corpus)

    start = random.choice(corpus)
    result = generate_text(markov_model, start)

    print("Generated Text:")
    print(result)
