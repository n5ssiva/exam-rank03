
Assignment name  : py_string_permutation_checker
Expected files   : py_string_permutation_checker.py
Allowed functions: None

  Write a function that determines if two strings are permutations of each other.
  Case sensitive. White-space and punctuation count as regular characters.
  Empty strings are permutations of each other.   
  
  Your function must be declared as follows:
  
      def string_permutation_checker(s1: str, s2: str) -> bool:
  
  Examples:
      string_permutation_checker("abc", "bca")              -> True
      string_permutation_checker("abc", "def")              -> False
      string_permutation_checker("listen", "silent")        -> True
      string_permutation_checker("hello", "bello")          -> False
      string_permutation_checker("", "")                              -> True
      string_permutation_checker("a", "")                   -> False
      string_permutation_checker("Abc", "abc")              -> False
      string_permutation_checker("a gentleman","elegant man")-> True


---

```python
def string_permutation_checker(s1: str, s2: str) -> bool:
d = {}

if len(s1) != len(s2):
	return False  

for c in s1:
	d[c] = d.get(c, 0) + 1
  
for c in s2:
	if c not in d:
		return False
	else:
		d[c] = d.get(c, 0) - 1

for val in d.values():
	if val != 0:
		return False
		
return True

if __name__ == "__main__":
	print(string_permutation_checker("aab", "aaa"))
```