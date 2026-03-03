def is_valid_url(url):
    """
    :param url: string
    :return: True if valid URL, False otherwise
    A valid URL:
    - starts with http:// or https://
    - has at least one dot in the domain
    - has no spaces
    """

    # must be string
    if type(url) != str:
        return False

    # no spaces allowed
    if " " in url:
        return False

    # check protocol
    if url.startswith("http://"):
        domain = url[7:]
    elif url.startswith("https://"):
        domain = url[8:]
    else:
        return False

    # domain must contain a dot
    if "." not in domain:
        return False

    # dot cannot be first or last
    if domain.startswith(".") or domain.endswith("."):
        return False

    return True

print(is_valid_url("http://google.com"))      # True
print(is_valid_url("http://google"))          # False
print(is_valid_url("ftp://google.com"))       # False