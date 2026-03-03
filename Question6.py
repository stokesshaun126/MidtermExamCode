# Write a function that checks if the passed parameter is a valid URL or not.

def isValidURL(url):
    """
    We are checking if the given url is valid.
    :param url: the URL being checked
    :return: If its valid
    """
    # 1) URLs cannot contain spaces, they have to be one continuous line
    if " " in url:
        return False

    # 2) checking whether it starts with http or https - as real web addresses MUST start with either of these
    if url.startswith("http://"):
        start = 7
    elif url.startswith("https://"):
        start = 8
    else:
        return False

    # 3) Now that the URL passed the http/https screening, we can focus on the rest of the URL
    rest = url[start:]

    # 4) Now we are just finding the webs name (we don't care about the specific page on the website) so stop at the first /
    slashPos = rest.find("/")
    if slashPos == -1:
        host = rest
    else:
        host = rest[:slashPos]

    # 5) Making sure something actually exists inbetween :// and the first / after.
    if host == "":
        return False

    # 6) Simple check to see if the domain has a period (.)
    if "." not in host:
        return False

    # 7) The web pages name should only use normal domain characters.
    allowed = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-."

    for ch in host:
        if ch not in allowed:
            return False

    return True

print(isValidURL("http://google.com")) #True as it fits everything
print(isValidURL("http://g@ogle.com")) # False as @ is not a normal domain character, so it fails there

print(isValidURL("htp://google.com")) #Fails at the https:// stage as it only has htp://
