  Assignment name  : py_string_sculptor
  Expected files   : py_string_sculptor.py
  Allowed functions: None
  --------------------------------------------------------------------------------
  
  Write a function that transforms a string by alternating the case of
  alphabetic characters only.
  Non-alphabetic characters remain unchanged and are NOT counted in the
  alternation index.
  The first alphabetic character should be lowercase, the second uppercase, etc.
  Spaces reset the alternation (next alpha after a space is lowercase again).
  
  Your function must be declared as follows:
  
      def string_sculptor(text: str) -> str:
  
  Examples:
      string_sculptor("hello")        -> "hElLo"
      string_sculptor("Hello World")  -> "hElLo wOrLd"
      string_sculptor("abc123def")    -> "aBc123DeF"
      string_sculptor("Python3.9!")   -> "pYtHoN3.9!"
      string_sculptor("")             -> ""

---

```python
def string_sculptor(text: str) -> str:
    i = 0
    res = ""
    for c in text:
        if c == ' ':
            res += c
            i = 0
        elif c.isalpha():
            if i % 2 == 0:
                res += c.lower()
            else:
                res += c.upper()
            i += 1
        else:
            res += c
            
    return res

if __name__ == "__main__":
    print(string_sculptor("hello"))

```
