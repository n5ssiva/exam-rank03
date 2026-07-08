def reverse(nested_list: list[int]) -> list[int]:
    nested_list.reverse()
    return list

def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    for list in matrix:
        reverse(list)
    return matrix

if __name__ == "__main__":
    print(mirror_matrix([[1,2,3],[4,5,6]]))