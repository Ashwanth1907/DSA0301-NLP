def check_agreement(subject, verb):

    subjects = {
        "he": ("singular", "third"),
        "she": ("singular", "third"),
        "it": ("singular", "third"),
        "we": ("plural", "first")
    }

    verbs = {
        "eats": "singular",
        "sleeps": "singular",
        "eat": "plural",
        "sleep": "plural"
    }

    subject = subject.lower()
    verb = verb.lower()

    if subject in subjects and verb in verbs:
        if subjects[subject][0] == verbs[verb]:
            return True

    return False


# Input
subject = input("Enter subject: ")
verb = input("Enter verb: ")

# Output
print(check_agreement(subject, verb))
