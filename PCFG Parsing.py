def sentence_probability(sentence):

    words = sentence.lower().split()

    if len(words) != 2:
        return 0.00

    np_probability = {
        "tom": 0.7,
        "ann": 0.3
    }

    vp_probability = {
        "sings": 0.4,
        "dances": 0.6
    }

    subject = words[0]
    verb = words[1]

    if subject in np_probability and verb in vp_probability:
        probability = 1.0 * np_probability[subject] * vp_probability[verb]
        return probability

    return 0.00


# Input
sentence = input("Enter a two-word sentence: ")

# Output
print("Probability:", sentence_probability(sentence))
