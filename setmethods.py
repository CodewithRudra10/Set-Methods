# s={1,2,4,6}
# s1={9,7,78,90}
# s.update(s1)
# print(s.union(s1))

# cities={"mumbai","delhi","bengaluru","hyderabad"}
# cities1={"mysore","delhi","mumbai","lucknow"}
# cities3=cities.difference(cities1)
# # print(cities3)
# # print(cities.isdisjoint(cities1))
# # print(cities.union(cities1))
# # print(cities.issuperset(cities1))
# # del cities1
# # print(cities)
# # cities.clear()
# # print(cities)
# item=cities.pop()
# print(cities)
# print(item)



# skills={
# "Python","Ai","recursion","startup"}
# print(type(skills))
# skills.add("Machine Learning")
# # skills.remove("Python")
# # skills.discard("AI")
# # print("Ai" in skills)
# # print(skills)

# # my_skills={"python","Ai","machine learning", "Java"}
# # friend_skills={"Java","Flask","Django","python"}
# # print(my_skills.intersection(friend_skills))
# # print(my_skills.union(friend_skills))
# # print(my_skills.symmetric_difference(friend_skills))
# # print(my_skills,friend_skills)


# # tech_stack={"python","Java","Ai","recursion","chatbot"}
# # print(f"{tech_stack},  duplicates gone")
# # if "Ai" in tech_stack:
# #     print(True)
# # if "Java" in tech_stack:
# #     print(False)

# # skills={"python","Ai","recursion"}
# # (skills.add("Machine Learning "))
# # (skills.discard("startup"))
# # (skills.remove("Ai"))
# # print(skills)


# duplicate_skills=["Python","AI","recursion","Startup","Python","AI"]
# unique_skills=set(duplicate_skills)
# print(unique_skills)
# print("Number of Unique Skills:",len(unique_skills))


# day1_visitors={"user123","user256","user235"}
# day2_visitors={"user555","user222","user123"}
# print(day1_visitors.union (day2_visitors))
# print(day1_visitors.intersection(day2_visitors))
# print(day1_visitors)

# set1={1,2,3,4}
# set2={3,4,5,6}
# print(common_elements(set1,set2))

# def count_letters(text):
#     count = {}                     # Create an empty dictionary
#     for char in text.lower():      # Loop through each character, make lowercase
#         if char.isalpha():         # Only count letters (ignore spaces, !, etc.)
#             if char in count:
#                 count[char] += 1   # If already seen, add 1
#             else:
#                 count[char] = 1    # First time seeing it
#     return count                   # Return the dictionary

# # Test it
# print(count_letters("Hello World!"))
# # Output: {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}

# my_string=("hello world")
# reversed_string=my_string[::-1]
# print(reversed_string)

# A={1,2,3,4}
# B={4,5,6,7}
# C={5,7,8,9}
# result=A^B^C
# print(sorted(result))


# set1={1,2,3,4}
# set2={4,5,6,7}
# set3={5,7,8,9}
# print(set2.issubset(set1))
# print(set1.issuperset(set2))
# print(set3.issubset(set1))

# from itertools import combinations

# s = {1, 2, 3}
# elements = list(s)  # [1, 2, 3]

# power_set = []

# # r means "choose r elements at a time"
# for r in range(len(elements) + 1):  # r from 0 to 3
#     for combo in combinations(elements, r):
#         power_set.append(set(combo))

# # Print them nicely
# for subset in power_set:
#     print(subset)


list1=[1,2,3,4,5]
list2=[4,5,6,7]
list3=[5,7,8,9,5]

set1= set(list1)
set2= set(list2)
set3= set(list3)
print(set1)
print(set2)
print(set3)
print((set1).intersection(set2).intersection(set3))