import string

def is_isogram(phrase):
    trim_phrase = [iteration for iteration in phrase.lower() if iteration.isalpha()]
    return len(trim_phrase) == len(set(trim_phrase))