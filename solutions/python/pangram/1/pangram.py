import string

def is_pangram(sentence):
    alphabet = set(string.ascii_lowercase)
    lo_sentence = set(sentence.lower())

    return alphabet <= lo_sentence







    
