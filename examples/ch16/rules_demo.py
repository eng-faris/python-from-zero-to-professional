def add(item, items=[]):
    items.append(item)
    return items


def read(path):
    try:
        return open(path).read()
    except:
        return None


names = list()
for i in range(len(names)):
    print(names[i])
