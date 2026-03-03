import requests

url = "https://www.gutenberg.org/cache/epub/43/pg43.txt" #getting our file to use in the beginning.

def download_book(url): #this will make a text file named "book.txt" using our chosen URL - in our case the book from gutenberg.org
    """
    Function for you to input the URL to the parameter (body of text) you want to find the long word in
    :param url: the book/file URL
    :return:
    """
    response = requests.get(url)
    print(response.status_code)

    file = open("book.txt", "w", encoding="utf-8")
    file.write(response.text)
    file.close()


def longestWordEndingAL(filename): #now we are finding the longest word in the previous file we downloaded
    """
    finding the longest word ending in 'al' in the previously decided URL file
    :param filename:
    :return:
    """

    longest = ""

    file = open(filename, "r", encoding="utf-8")

    for line in file:

        words = line.split()

        for w in words:

            w = w.lower()

            # we want to clean up all the words so that they do not include any punctuation making them longer
            w = w.replace(",", "")
            w = w.replace(".", "")
            w = w.replace("!", "")
            w = w.replace("?", "")
            w = w.replace(":", "")
            w = w.replace(";", "")
            w = w.replace('"', "")
            w = w.replace("'", "")
            w = w.replace("(", "")
            w = w.replace(")", "")
            w = w.replace("-", "")

            if w.endswith("al"): #finding the words that end with "al"
                if len(w) > len(longest):
                    longest = w

    file.close()
    return longest # returning the longest word that our function found

download_book(url)

answer = longestWordEndingAL("book.txt")
print("Longest word in our chosen file ending in 'al':", answer) #we have found that the longest word ending in al in the book is 'transcendental'
