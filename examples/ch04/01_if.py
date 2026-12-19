for cents in (500, 2500, 15000):
    if cents >= 10000:
        size = "large"
    elif cents >= 1000:
        size = "medium"
    else:
        size = "small"
    print(cents, size)
