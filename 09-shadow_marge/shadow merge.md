
## subject :
Assignment name  : py_shadow_merge
Expected files   : py_shadow_merge.py
Allowed functions : None

---
  Write a function that merges two sorted lists into one sorted list.
  
  Your function must be declared as follows:
  
      def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
  
  Examples:
      shadow_merge([1,3,5], [2,4,6])    -> [1,2,3,4,5,6]
      shadow_merge([1,2,3], [4,5,6])    -> [1,2,3,4,5,6]
      shadow_merge([1], [2,3,4])        -> [1,2,3,4]
      shadow_merge([], [1,2,3])         -> [1,2,3]
      shadow_merge([1,1,2], [1,3,3])    -> [1,1,1,2,3,3]

---

## easy bubble sort 

```python
def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
	l1 = list(list1)
	l2 = list(list2)
	res = l1 + l2
	n = len(res)
	
	for i in range(n):
		for j in range(0, n - 1 - i):
			if res[j] > res[j + 1]:
				res[j], res[j + 1] = res[j + 1], res[j]
	return res
	
if __name__ == "__main__":
	print(shadow_merge([1,1,2], [1,3,3]))
```