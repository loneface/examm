def check_anagram(word1: str, word2: str) -> bool:
    word1 = word1.lower()
    word2 = word2.lower()

    return sorted(word1) == sorted(word2)

word1 = input("1-so'zni kiriting: ")
word2 = input("2-so'zni kiriting: ")

print(check_anagram(word1, word2))