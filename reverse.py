sentence = input("Enter a sentence: ")

words = sentence.split()      # split sentence into words
reversed_words = words[::-1]  # reverse the list
result = " ".join(reversed_words)

print("Reversed sentence:", result)
