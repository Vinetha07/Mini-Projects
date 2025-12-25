def flames(name1, name2):
    name1 = name1.replace(" ", "").lower()
    name2 = name2.replace(" ", "").lower()

    # Remove common characters
    n1 = list(name1)
    n2 = list(name2)

    for ch in name1:
        if ch in n2:
            n1.remove(ch)
            n2.remove(ch)

    # Remaining letters count
    count = len(n1) + len(n2)

    flames_list = ["F", "L", "A", "M", "E", "S"]

    # Elimination process
    while len(flames_list) > 1:
        split_index = (count % len(flames_list)) - 1

        if split_index >= 0:
            flames_list = flames_list[split_index + 1:] + flames_list[:split_index]
        else:
            flames_list = flames_list[:len(flames_list) - 1]

    result = flames_list[0]

    meaning = {
        "F": "Friends",
        "L": "Love",
        "A": "Affection",
        "M": "Marriage",
        "E": "Enemy",
        "S": "Sister"
    }

    return meaning[result]


# ---- main program ----
name1 = input("Enter first name: ")
name2 = input("Enter second name: ")

print("Result:", flames(name1, name2))
