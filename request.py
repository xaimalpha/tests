import requests
import time 



bins = [424631,546616,542418,546325,517805,424631,488890,480239,412299,480213,480260,414709,470712]

# bin = input("Enter your bin 6 digits: ").strip()
result = []

# for bin in bins:
#     url = f"https://bins.antipublic.cc/bins/{bin}"
#     res = requests.get(url)
#     data = res.json()
#     result.append(data)

# print(result)




# print(data["country"])
# print(data["level"])













# get_url = "http://localhost:3000/users"
# post_url = "http://localhost:3000/posts"

# data = {
#     "userId": "1",
#     "title": "learn",
#     "body": "Localhost par JSON server chalana bahut aasaan nhi hai."
# }


# postdata = requests.post(post_url,data=data)

# print(postdata.status_code)
# print(postdata)







# response = requests.get(post_url,params={"id": "1"})
# data = response.json()
# print(response.status_code)
# print(data)







# url = "https://jsonplaceholder.typicode.com/posts"

# new_data = {
#     "title": "Meri Pehli Post",
#     "body": "Python se POST request bhejna bahut aasaan hai.",
#     "userId": 1
# }

# res = requests.post(url,json=new_data)
# response = requests.get(url)

# data = response.json()
# for t in data:
#     print(t["title"])
# print(data[0]["userId=1"])
# print(data[0]["id=101"])


# print("stats", res.status_code)
# print("json", res.json())






# start = time.time()
# try:
#     response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
#     if response.status_code == 200:
#         print("Api is Working")  
#     data = response.json()
# except Exception as e:
#     print("error", e)




# end = time.time()
# total = end - start
# total_ms = total * 1000

# print(f"Seconds: {round(total, 3)} s")
# print(f"Milliseconds: {round(total_ms, 2)} ms")
