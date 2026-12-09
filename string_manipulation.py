# Student Name: Charles Ajjan
# Course: CMP 131
# Week: 12
# Lab: 1
# Assignment: String Manipulation
# Date: 12/3/26
# String Analyzer Program


# This program takes a user's sentence or phrase and performs various
# string manipulation, slicing, and analysis operations.

def main():
# Display a descriptive title
    print("=" * 40)
    print("       STRING ANALYZER PROGRAM")
    print("=" * 40)
# Prompt the user and reject empty or space-only entries
    while True:
        raw_input = input("\nEnter a sentence or phrase: ")
# Remove leading and trailing spaces using strip()
        text = raw_input.strip()
        if len(text) > 0:
            break
        else:
            print("Error: Input cannot be empty or contain only spaces. Please try again.")
    print("\n--- Basic String Information ---")
    print(f"Cleaned Text: '{text}'")
# Calculate string length using len()
    length = len(text)
    print(f"String Length: {length} characters")
# Obtain first and last characters using positive and negative indexing
    first_char = text[0]
    last_char = text[-1]
    print(f"First Character: '{first_char}'")
    print(f"Last Character: '{last_char}'")
# Display string slices (first 5, last 5, every second character, and reversed)
    print("\n--- String Slices ---")
    print(f"First 5 characters: '{text[:5]}'")
    print(f"Last 5 characters: '{text[-5:]}'")
    print(f"Every 2nd character: '{text[::2]}'")
    print(f"Reversed string: '{text[::-1]}'")
# Display uppercase and lowercase versions using upper() and lower()
    print("\n--- Case Conversions ---")
    print(f"Uppercase: {text.upper()}")
    print(f"Lowercase: {text.lower()}")
# Replace text using replace() and handle missing target text
    print("\n--- Text Replacement ---")
    target = input("Enter a word or substring to replace: ")
    if target == "" or target not in text:
        print(f"Notice: '{target}' was not found in the text. No replacement made.")
    else:
        replacement = input(f"Enter the new text to replace '{target}': ")
        modified_text = text.replace(target, replacement)
        print(f"Modified Text: {modified_text}")
# Split the string into a list of words using split() and count them
    print("\n--- Word Analysis ---")
    words = text.split()
    word_count = len(words)
    print(f"Word List: {words}")
    print(f"Total Word Count: {word_count}")
# Use a loop to process the words (displaying each word and its character count)
    print("\n--- Word Breakdown ---")
    for index, word in enumerate(words, start=1):
        print(f"Word {index}: '{word}' ({len(word)} characters)")
    print("\nAnalysis complete!")
# Call the main() function to run the program
if __name__ == "__main__":
    main()
