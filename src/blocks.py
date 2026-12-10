


def markdown_to_blocks(text: str) -> list[str]:
    res = []
    splitted = text.split("\n\n")
    for i, item in enumerate(splitted):
         splitted[i] = item.strip()
         splitted[i] = splitted[i].strip("\n")
         if splitted[i] != "":
             res.append(splitted[i])
    return res

