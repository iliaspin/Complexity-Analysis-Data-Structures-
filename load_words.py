def load_words(filename, max_words=None):
    """
    Διαβάζει ένα αρχείο κειμένου, κρατά μόνο γράμματα σε πεζά
    και επιστρέφει μια λίστα λέξεων (προαιρετικά έως max_words λέξεις).
    """
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()

    cleaned_chars = []
    for ch in text:
        if ch.isalpha():
            cleaned_chars.append(ch.lower())
        else:
            cleaned_chars.append(" ")

    words = "".join(cleaned_chars).split()

    if max_words is not None:
        return words[:max_words]
    return words
