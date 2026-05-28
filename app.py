def is_palindrome(word):
    return word == word[::-1]

if __name__ == "__main__":
    word = input("Enter word: ")

    if is_palindrome(word):
        print("Palindrome")
    else:
        print("Not Palindrome")