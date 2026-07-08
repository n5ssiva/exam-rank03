def sort_key(word: str) -> tuple:
    length = len(word)
    lower_version = word.lower()
    vowel_count = 0
    for c in lower_version:
        if c in "aeiou":
            vowel_count += 1
    return (length, lower_version, word, vowel_count)

def cryptic_sorter(strings: list[str]) -> list[str]:
    result = list(strings)
    for i in range(1, len(result)):
        current = result[i]
        current_key = sort_key(current)
        j = i - 1
        while j >= 0 and sort_key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result

if __name__ == "__main__":
    print(cryptic_sorter(['aaa', 'bbb', 'AAA', 'BBB']))