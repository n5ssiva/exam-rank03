def echo_validator(text: str) -> bool:
    
    if text == "":
        return False

    text = text.lower()

    temp = ""
    for c in text:
        if c != " ":
            temp += c
        text = temp

    left = 0
    right = len(text) - 1

    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True

if __name__ == "__main__":
    print(echo_validator("nassin"))