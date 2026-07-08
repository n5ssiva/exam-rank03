def anagram(s1: str, s2: str) -> bool:

    if s1 == '' and s2 == '':
        return True

    tmp = ""
    for c in s1:
        if c != " ":
            tmp += c
    s1 = tmp

    tmp = ""
    for c in s2:
        if c != " ":
            tmp += c
    s2 = tmp

    s1 = s1.lower()
    s2 = s2.lower()

    if len(s1) != len(s2):
        return False

    for c in s1:
        if (s1.count(c) != s2.count(c)):
            return False
        for c in s2:
            if (s2.count(c) != s1.count(c)):
                return False    
        return True



if __name__ == "__main__":
    print("true ->", anagram("listen", "silent"))
    print("false ->", anagram("nassim", "chouaf"))
    print("false ->", anagram("123", "12"))
    print(anagram("", ""))