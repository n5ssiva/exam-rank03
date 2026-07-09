  Assignment name  : py_bracket_validator
  Expected files   : py_bracket_validator.py
  Allowed functions: None
  --------------------------------------------------------------------------------
  
  Write a function that checks if the brackets in a string are valid.
  
  A string is valid if every opening bracket has a matching closing bracket
  in the correct order.
  
  Allowed brackets: (), [], {}
  
  Your function must be declared as follows:
  
      def bracket_validator(s: str) -> bool:
  
  Examples:
      bracket_validator("()")           -> True
      bracket_validator("()[]{}")       -> True
      bracket_validator("(]")           -> False
      bracket_validator("([)]")         -> False
      bracket_validator("{[]}")         -> True
      bracket_validator("hello(world)") -> True
      bracket_validator("((())")        -> False
      bracket_validator("")             -> True

---
```python
def bracket_validator(s: str) -> bool:
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    
    for c in s:
        if c in ('(', '[', '{'):
            stack.append(c)
        elif c in (')', ']', '}'):
            if stack == []:
                return False
            last = stack.pop()
            if last != pairs[c]:
                return False
            
    return stack == []
```

 # Explication : 
- for each c in s
	- if it's an opening bracket -> it added it to a stack
	- if it's a closing bracket -> 
		- it check if the stack is empty -> False (no opening to complete the closing one)
		- it put the last of the stack in a variable "last", and check if "last" has is partner in the dict