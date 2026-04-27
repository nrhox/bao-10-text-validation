import re


def validation_text(text: str, blacklist: list[str]):
    if len(text) < 8:
        return False, "Teks minimal 8 karakter"

    if not any(c.isupper() for c in text) or not any(c.islower() for c in text):
        return False, "Teks harus mengandung huruf kapital dan huruf non kapital"

    remove_space = text.replace(" ", "")
    current_text = text

    blacklist = sorted(blacklist, key=len, reverse=True)

    for word in blacklist:
        if word.lower() in remove_space.lower():
            pattern = r"".join([re.escape(char) + r"\s*" for char in word])

            def replace_with_star(match):
                return "*" * len(match.group(0))

            current_text = re.sub(
                pattern, replace_with_star, current_text, flags=re.IGNORECASE
            )

    return True, current_text


bad_word = [
    "ngentot",
    "jir",
    "ajg",
    "ajig",
    "memek",
    "tempek",
    "jancok",
    "bajingan",
    "kire",
    "iclik",
    "kentu",
    "ngewe",
    "kontol",
    "titit",
    "celeng",
    "tolol",
    "bego",
    "ndlogok",
    # dan lain sebagainya
]
example = "Keren jir"

is_valid, result = validation_text(example, bad_word)
if is_valid:
    print(result)
else:
    print(result)
