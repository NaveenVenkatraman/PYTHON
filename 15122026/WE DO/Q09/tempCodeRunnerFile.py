phrase = input("Enter the phrase : ").strip().lower()
cleaned_phrase = phrase[::-1]


if(len(phrase) == 0):
    print("No text entered")
else:
    print("Cleaned Phrase : ",phrase)
    print("Palindrome : ",phrase == cleaned_phrase)