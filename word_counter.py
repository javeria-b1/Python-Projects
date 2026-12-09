#                       Word counter


name = input("Enter your name: ")
project_name = "Word Counter"

print("Hello",name,"Welcome to",project_name.title())

# Simple Word Counter

while True:
    text = input("\nEnter a sentence or paragraph: ")

    words = text.split()          # spliting the text into list of 
    word_count = len(words)
    char_count = len(text)


    # count letters only (not spaces)
    letter_count = 0
    for ch in text:
        if ch.isalpha():
            letter_count += 1

    print("\n--- Result ---")
    print("Words:", word_count)
    print("Characters (with spaces):", char_count)
    print("Letters only:", letter_count)


    # ask for a word to count
    search = input("\nWhich word do you want to count? (press Enter to skip): ").lower()
    if search != "":
        times = 0
        for word in words:
            if word.lower() == search:
                times += 1
        print(f"'{search}' appears {times} time(s).")

    again = input("\nDo you want to calculate again? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye!")
        break
