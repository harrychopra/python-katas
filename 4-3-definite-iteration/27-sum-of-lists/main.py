def list_sum(nums1: list[int], nums2: list[int]) -> list[int]:
    return [nums1[i] + nums2[i] for i in range(len(nums1))]


if __name__ == "__main__":
    a = [1, 2, 3]
    b = [7, 8, 9]
    print(list_sum(a, b))  # [8, 10, 12]
