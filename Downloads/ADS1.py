# 1
# def print_1_to_n(n):
#     if n == 0:
#         return
#     print_1_to_n(n - 1)
#     print(n, end=" ")

# print_1_to_n(6)

# 2
# def print_n_to_1(n):
#     if n == 0:
#         return
#     print(n, end=" ")
#     print_n_to_1(n - 1)

# print_n_to_1(10)


# 3
# def sum_n_to_1(n):
#     if n == 0:
#         return 0
#     return n+sum_n_to_1(n-1)
    
# print(sum_n_to_1(5))


# 4
# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n*factorial(n-1)

# print(factorial(5))


# 5
# def power(a, b):
#     if b == 0:
#         return 1
#     return a*(power(a, b-1))

# print(power(2, 4))


# 6    
# def sum_of_digits(n):
#     if n == 0:
#         return 0
#     return n%10 + (sum_of_digits(n//10))

# print(sum_of_digits(174))


# 7
# def count_digits(n):
#     if n == 0:
#         return 0
#     return 1 + count_digits(n // 10)

# print(count_digits(5432))


# 8
# def reverse_num(n):
#     if n == 0:
#         return
#     print(n % 10, end="")
#     reverse_num(n // 10)

# reverse_num(12345)


# 9
# def fibonacci(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return fibonacci(n - 1) + fibonacci(n - 2)

# print(fibonacci(10))


# 10
# def Palindrome(s):
#     if len(s) <= 1:
#         return True
#     if s[0] != s[-1]:
#         return False
#     return Palindrome(s[1:-1])

# print(Palindrome("level"))
# print(Palindrome("levll"))

# 11 
# def sum_array(arr):
#     if len(arr) == 0:
#         return 0
#     return arr[0] + sum_array(arr[1:])

# print(sum_array([3, 5, 2, 7]))


# # 12
# def Max(arr):
#     if len(arr) == 1:
#         return arr[0]

#     max_rest = Max(arr[1:])

#     if arr[0] > max_rest:
#         return arr[0]
#     else:
#         return max_rest
    
# arr = [2, 4 , 3 ,5]
# print(Max(arr))


# 13
# def count_occurrences(arr, target):
#     if len(arr) == 0:
#         return 0

#     if arr[0] == target:
#         return 1 + count_occurrences(arr[1:], target)
#     else:
#         return count_occurrences(arr[1:], target)
    
# arr = [6, 5, 4 ,1, 1, 2]
# print(count_occurrences(arr, 1))


# 14
# def linear_search(arr, target):
#     if len(arr) == 0:
#         return False
#     if arr[0] == target:
#         return True
    
#     return linear_search(arr[1:], target)

# arr = [1, 4, 5, 6 ,3, 9]
# if linear_search(arr, 9):
#     print("Found")
# else:
#     print("Not found")


# 15
def is_sorted(arr):
    if len(arr) <= 1:
        return True
    if arr[0] > arr[1]:
        return False
    return is_sorted(arr[1:])

arr = [1,2,3,5]
print(is_sorted(arr))