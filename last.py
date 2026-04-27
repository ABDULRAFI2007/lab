def length_of_last_word(s):
    words = s.strip().split()  # Remove spaces and split into words
    return len(words[-1])      # Length of last word


# Example usage
text = "Hello World"
print("Length of last word:", length_of_last_word(text))