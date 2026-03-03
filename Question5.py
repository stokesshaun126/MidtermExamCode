def palindrome(word):
    """
    we are checking if a word is a palindrome
    :param word: the word we are testing
    :return: whether it is or isn't a palindrome
    """
    if word == word[::-1]:
        return True
    else:
        return False

print(palindrome("1414884937242655719669145562427394884141")) # returns false - not a palindrome
