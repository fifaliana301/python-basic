# def two_sum_target(numbers_array=None, target=0):
#     if numbers_array is None :
#         numbers_array = []

#     seen = {}

#     for i in range(len(numbers_array)):
#         complement = target - numbers_array[i]

#         if complement in seen:
#             return[seen[complement], i]

#         seen[numbers_array[i]] = i

#     return []


# utiliser directement enumerate() au lieu de range(len(...)).

def two_sum_target(numbers_array, target):
    seen = {}

    for i, number in enumerate(numbers_array):
        complement = target - number

        if complement in seen:
            return [seen[complement], i]

        seen[number] = i

    return []


number_array = [4, 6, 2, 4, 8, 7, 9, 3]
target = 7

print(two_sum_target(number_array, target))
# [3, 7]