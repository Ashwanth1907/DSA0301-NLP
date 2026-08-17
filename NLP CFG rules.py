def parse_cfg(sentence):
    words = sentence.lower().split()

    if len(words) != 5:
        return "Invalid Sentence"

    # Check NP -> Det N
    if words[0] in ["the", "a"] and words[1] in ["dog", "cat", "bone"]:
        # Check VP -> V NP
        if words[2] in ["chased", "found"]:
            if words[3] in ["the", "a"] and words[4] in ["dog", "cat", "bone"]:
                
                # Parse tree
                tree = f"""
S
├── NP
│   ├── Det → {words[0]}
│   └── N → {words[1]}
└── VP
    ├── V → {words[2]}
    └── NP
        ├── Det → {words[3]}
        └── N → {words[4]}
"""
                return "Valid Parse Tree:" + tree

    return "Invalid Sentence"


# Input
sentence = input("Enter a sentence: ")

# Output
print(parse_cfg(sentence))
