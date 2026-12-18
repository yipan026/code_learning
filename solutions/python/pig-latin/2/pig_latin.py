def transform(text):
    vowells_list = {"a", "e", "i", "o", "u"}
    c_index = 0

    if text[0] in vowells_list or text[0:2] in {"xr", "yt"}:
        return text + "ay"
    if text[0:2] == "qu":
        return text[2:] + text[0:2] + "ay"
    while c_index < len(text):
        if text[c_index] in vowells_list:
            break
        if c_index > 0 and text[c_index] == "y":
            break
        c_index += 1

    if c_index > 0 and text[c_index - 1 : c_index + 1] == "qu":
        c_index += 1
    return text[c_index :] + text[: c_index] + "ay"

def translate(text):
    return " ".join(transform(word) for word in text.split())