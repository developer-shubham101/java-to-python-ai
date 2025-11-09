"""Coding exercise: working with data structures.

Practice creating and manipulating lists, tuples, sets, and dictionaries.
"""


def main() -> None:
    """Run the exercise."""
    print("=" * 60)
    print("Coding Exercise: Data Structures")
    print("=" * 60)
    
    # 1. Create a list of your top 3 favorite programming languages
    languages = ["Python", "Java", "C++"]
    print(f"\n1. Top 3 languages: {languages}")
    
    # 2. Add one more language
    languages.append("Go")
    print(f"2. After adding 'Go': {languages}")
    
    # 3. Convert it into a tuple
    languages_tuple = tuple(languages)
    print(f"3. As tuple: {languages_tuple}")
    print(f"   Type: {type(languages_tuple)}")
    
    # 4. Make a set of unique letters from the languages
    all_letters = "".join(languages)
    unique_letters = set(all_letters)
    print(f"4. Unique letters: {sorted(unique_letters)}")
    print(f"   Total unique letters: {len(unique_letters)}")
    
    # 5. Create a dictionary mapping language -> length of name
    lang_length = {lang: len(lang) for lang in languages}
    print(f"5. Language name lengths: {lang_length}")
    
    # Bonus: Additional operations
    print("\n" + "=" * 60)
    print("Bonus Operations:")
    print("=" * 60)
    
    # Find longest language name
    longest = max(lang_length.items(), key=lambda x: x[1])
    print(f"Longest language name: {longest[0]} ({longest[1]} characters)")
    
    # Sort languages by length
    sorted_by_length = sorted(lang_length.items(), key=lambda x: x[1])
    print(f"Languages sorted by length: {sorted_by_length}")


if __name__ == "__main__":
    main()

