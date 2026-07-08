def pattern_tracker(text: str) -> int:
    i = 0
    count = 0
    while i < len(text) - 1:
        if '0' <= text[i] <= '9' and '0' <= text[i + 1] <= '9':
            if ord(text[i + 1]) == ord(text[i]) + 1:  #ord() acceder a la valeur ascii
                count += 1
        i += 1
    return count

if __name__ == "__main__":
    print(pattern_tracker("123123123"))