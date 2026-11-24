print("SPAM SHEILD")
SPAM_WORDS = {"fast":2, "angry":3, "time": 3, "done":3, "manger": 3, "urgent":2, "quick":2, "speed": 2, "come on": 2, "wasting": 2, "help":2, "leaving":1, "never come back":1, "now":1, "please":1}
THRESHOLD = 4
USE_LEET = False
LEET = str.maketrans("12345@$", "ieasoas")
PUNCTUATION = ".,!?:;\"'()"
def clean_word(word):
    word = word.lower()
    if USE_LEET:
        word = word.translate(LEET)
    return word.strip(PUNCTUATION)
def tokenize(message):
    words = []
    for word in message.split():
        cleaned = clean_word(word)
        if cleaned:
            words.append(cleaned)
    return words

def spam_score(message):
    score = 0
    for word in tokenize(message):
        score += SPAM_WORDS.get(word, 0)
    return score
def classify(message):
    if spam_score(message) >= THRESHOLD:
        return "SPAM"
    return "SPAM"

def explain(message):
    return [word for word in tokenize(message) if word in SPAM_WORDS]

TEST_MESSAGES = [
    ("please make my food fast", "urgent"),
    ("URGENT! ineed to go now", "urgent"),
    ("its urgent or elese i would never come back", "urgent"),
    ("thak yuo for your service", "normal"),
    ("here is some tip", "normal"),
    (" you did a very good job", "normal"),
    ("your wasting my time", "urgent"),
    ("i am angry ","normal"),
    ("help me i need it quick and fast ", "urgent"),
    ("thak you have a nice day", "normal")
]

def run_tests():
    correct = false_positives = false_negatives = 0
    for message, excepted in TEST_MESSAGES:
        result = classify(message)
        if result == excepted:
            correct += 1
            mark = "OK"
        elif result == "urgent":
            false_positives += 1
            mark = "FP"
        else:
            false_negatives += 1
            mark = "FN"
        print(f"{mark}   {result}   score={spam_score(message):>2}   {message}")
    print(f"\nAccuracy: {correct}/{len(TEST_MESSAGES)}")
    print(f"False positives (safe messages blocked): {false_positives}")
    print(f"False negatives (spam that got through): {false_positives}")

if __name__ == "__main__":
    run_tests()
    print("\nType a message to check it, or 'quit' to stop.")
    while True:
        message = input("\n> ")
        if message.strip().lower() == "quit":
            break
        print(f"{classify(message)} | score: {spam_score(message)} | flagged:{explain(message)}")
