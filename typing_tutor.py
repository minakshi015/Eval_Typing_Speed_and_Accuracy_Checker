import time
SENTENCES =[
    "Hello, World!",
    "Python is fun to learn.",
    "Practice makes perfect!",
]
PUNCTUATION = ".,!?;:'\"-"

def clean_text(text):
    text=text.lower()
    for mark in PUNCTUATION:
        text = text.replace(mark, "")
    return text.split()

def count_correct(original, typed):
    original_words = clean_text(original)
    typed_words = clean_text(typed)
    correct = 0
    for i in range(min(len(original_words), len(typed_words))):
        original_word = original_words[i]
        typed_word = typed_words[i]
        if typed_word.startswith(original_words[i]):
            correct = correct + len(original_words[i])
        else:
            for j in range(min(len(original_word), len(typed_word))):
                if typed_word[j] == original_word[j]:
                    correct += 1
    return correct

def total_letters(sentence):
    total = 0
    for word in clean_text(sentence):
        total += len(word)  
    return total

def accuracy(original, typed):
    total = total_letters(original)
    if total ==0:
        return 0.0
    return round(count_correct(original, typed) / total * 100, 1)

def check_attempt(sentence, typed, seconds):
    return{
        "sentence": sentence,
        "typed": typed,
        "accuracy": accuracy(sentence, typed),
        "time": round(seconds, 2),
    }
    
def average_accuracy(records):
    if len(records) == 0:
        return 0.0
    total = 0
    for record in records:
        total += record["accuracy"]
    return round(total / len(records), 1)

def run_tutor(sentences):
    records = []
    for sentence in sentences:
        print()
        print("tYpe this:", sentence)
        start = time.time()
        typed = input("> ")
        seconds = time.time() - start
        record = check_attempt(sentence, typed, seconds)
        records.append(record)
        print("Correct characters:", count_correct(sentence, typed), "of", total_letters(sentence))
        print("Accuracy:", str(record["accuracy"]) + "%")
        print("Time Taken:", str(record["time"]) + " seconds")
    return records

def print_summary(records):
    print()
    print("--Summary--")
    for record in records:
        print(record["sentence"], "->", str(record["accuracy"]) + "%" , "in", record["time"], "seconds")
        print("Average Accuracy:", str(average_accuracy(records)) + "%")

if __name__ == "__main__":
    print("Typing Tutor - type each sentence and press Enter.")
    results = run_tutor(SENTENCES)
    print_summary(results)