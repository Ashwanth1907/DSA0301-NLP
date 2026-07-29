from collections import Counter

# -----------------------------
# Sample Dataset
# -----------------------------
corpus = [
    "i like python",
    "i like coding",
    "python is easy",
    "i enjoy coding"
]

# Tokenize words
words = []
for sentence in corpus:
    words.extend(sentence.split())

word_counts = Counter(words)
total_words = len(words)
vocab_size = len(word_counts)

# Create Bigrams
bigrams = []
for sentence in corpus:
    tokens = sentence.split()
    for i in range(len(tokens) - 1):
        bigrams.append((tokens[i], tokens[i + 1]))

bigram_counts = Counter(bigrams)

# -----------------------------
# Option 1: Laplace Smoothing
# -----------------------------
def laplace_smoothing():
    print("\n===== Option 1: Laplace (Add-One) Smoothing =====\n")

    for word in word_counts:
        probability = (word_counts[word] + 1) / (total_words + vocab_size)
        print(f"{word:10} : {probability:.4f}")

    unseen = "java"
    probability = (word_counts[unseen] + 1) / (total_words + vocab_size)

    print("\nUnseen Word:", unseen)
    print("Probability =", round(probability, 4))


# -----------------------------
# Option 2: Bigram Language Model
# -----------------------------
def bigram_model():
    print("\n===== Option 2: Bigram Language Model =====\n")

    for bigram in bigram_counts:
        w1, w2 = bigram

        probability = (bigram_counts[bigram] + 1) / (word_counts[w1] + vocab_size)

        print(f"P({w2}|{w1}) = {probability:.4f}")


# -----------------------------
# Option 3: Simple Backoff Model
# -----------------------------
def backoff_model():
    print("\n===== Option 3: Simple Backoff Language Model =====\n")

    test_pairs = [
        ("i", "like"),
        ("like", "python"),
        ("coding", "is"),
        ("python", "coding")
    ]

    for w1, w2 in test_pairs:

        if (w1, w2) in bigram_counts:
            probability = bigram_counts[(w1, w2)] / word_counts[w1]
            print(f"P({w2}|{w1}) = {probability:.4f} (Bigram)")
        else:
            probability = (word_counts[w2] + 1) / (total_words + vocab_size)
            print(f"P({w2}|{w1}) = {probability:.4f} (Backoff)")


# -----------------------------
# Option 4: Compare MLE & Laplace
# -----------------------------
def compare_models():
    print("\n===== Option 4: Compare MLE and Laplace =====\n")

    print("Word\t\tMLE\t\tLaplace")

    for word in word_counts:
        mle = word_counts[word] / total_words
        laplace = (word_counts[word] + 1) / (total_words + vocab_size)

        print(f"{word:10}\t{mle:.4f}\t\t{laplace:.4f}")

    unseen = "java"

    mle = word_counts[unseen] / total_words
    laplace = (word_counts[unseen] + 1) / (total_words + vocab_size)

    print("\nUnseen Word:", unseen)
    print("MLE      =", round(mle, 4))
    print("Laplace  =", round(laplace, 4))


# -----------------------------
# Main Menu
# -----------------------------
while True:

    print("\n========== Language Model Assignment ==========")
    print("1. Laplace (Add-One) Smoothing")
    print("2. Bigram Language Model with Smoothing")
    print("3. Simple Backoff Language Model")
    print("4. Compare MLE and Laplace")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        laplace_smoothing()

    elif choice == "2":
        bigram_model()

    elif choice == "3":
        backoff_model()

    elif choice == "4":
        compare_models()

    elif choice == "5":
        print("\nThank you!")
        break

    else:
        print("\nInvalid Choice! Please try again.")
