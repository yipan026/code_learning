def response(hey_bob):
    hey_bob = hey_bob.strip()
    if hey_bob.isupper():
        if hey_bob.endswith("?"):
            return "Calm down, I know what I'm doing!"
        return "Whoa, chill out!"
    if hey_bob.endswith("?"):
        return "Sure."
    if not hey_bob or hey_bob.isspace():
        return "Fine. Be that way!"
    return "Whatever."
    
