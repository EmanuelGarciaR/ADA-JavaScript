def merge_sort(list_ex: list[int]) -> list[int]:
    mid: int = (len(list_ex)-1) //2
    otra = list_ex[:mid]
    merge_sort(otra)