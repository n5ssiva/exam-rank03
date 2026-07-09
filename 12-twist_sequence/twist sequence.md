  Assignment name  : py_twist_sequence
  Expected files   : py_twist_sequence.py
  Allowed functions: None
  --------------------------------------------------------------------------------
  
  Write a function that rotates an array to the right by k positions.
  Rotating right by k means the last k elements move to the front.
  
  Your function must be declared as follows:
  
      def twist_sequence(arr: list[int], k: int) -> list[int]:
  
  Examples:
      twist_sequence([1,2,3,4,5], 2)  -> [4,5,1,2,3]
      twist_sequence([1,2,3], 1)      -> [3,1,2]
      twist_sequence([1,2,3,4], 0)    -> [1,2,3,4]
      twist_sequence([1,2,3], 5)      -> [2,3,1]
      twist_sequence([], 3)           -> []

---

```python
def twist_sequence(arr: list[int], k: int) -> list[int]:
    if k == 0:
        return arr
    if arr == []:
        return arr
    
    k = k % len(arr)

    end = arr[-k:]
    start = arr[:-k]

    res = end + start

    return res

if __name__ == "__main__":
    print(twist_sequence([1,2,3,4,5], 2))
    print(twist_sequence([1,2,3], 5))
```
