# Prob1:

# def format_phone_number(phone: str) -> str:
     
#     country = phone[:4]
#     code = phone[4:6]
#     num = phone[6:]

#     i = num[0:3]
#     n = num[3:5]
#     m = num[5:7]

#     return f"{country} ({code}) {i}-{n}-{m}"
# print(format_phone_number("+998971234567"))




# Prob2:

# def calculate_difference_percentage(user1: set, user2: set) -> float:

#     if not user1 and not user2:
#         return 0.0
    
#     difference = user1.symmetric_difference(user2)
#     total = user1.union(user2)

#     percentage = (len(difference)/ len(total)) * 100
#     return round(percentage, 1)

# user1 = {"Titanic", "Avatar", "Inception", "Matrix"}
# user2 = {"Avatar", "Inception", "IronMan"}

# print(calculate_difference_percentage(user1, user2))
# print(calculate_difference_percentage({"A", "B"}, {"A", "B"}))




# Prob3:

# def group_by_average(nums: list[int]) -> dict:
#     if not nums:
#         return{"kichik": [], "katta": []}
    
#     avg = sum(nums) / len(nums)

#     kichik = [n for n in nums if n < avg]
#     katta = [n for n in nums if n > avg]

#     return {
#         "kichik": kichik,
#         "katta": katta
#     }
# print(group_by_average([2, 7, 4, 9, 10, 5, 3]))




# Prob4:
# import json

# with open("weather.json", "r", encoding="utf-8") as file:
#     weather = json.load(file)

# best_city = [
#     w["city"]
#     for w in weather
#     if 25 <= w["temperature"] <= 30 and w["humidity"] < 40
# ]

# issiq = [w["city"] for w in weather if w["temperature"] > 32]
# ortacha = [w["city"] for w in weather if 27 <= w["temperature"] <= 32]
# sovuq = [w["city"] for w in weather if w["temperature"] < 27]

# noqulay = [
#     f"{w["city"]} ({w["temperature"]})°C, {w["humidity"]}%"
#     for w in weather
#     if w["temperature"] >= 32 and w["humidity"] <= 35
# ]

# print("\n Sayohat uchun qulay shaharlar: ")
# for c in best_city:
#     print("-", c)

# print("\nIssiq: ")
# for c in issiq:
#     print("-", c)

# print("\n O'rtacha: ")
# for c in ortacha:
#     print("-", c)

# print("\nSovuq: ")
# for c in sovuq:
#     print("-", c)

# print("\nNoqulay shaharlar: ")
# for c in noqulay:
#     print("-", c)