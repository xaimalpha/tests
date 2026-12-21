# import json
# import uuid

# try:
#     with open("student.json", "r") as f:
#         data = json.load(f)
#         print(data)
# except FileNotFoundError:
#     data = []

# student = {
#     "name": "sameer",
#     "id": str(uuid.uuid4())[:8],
#     "age": 20,
#     "course": "failed",
#     "address": {
#         "country": "india",
#         "city": "punjab",
#         "pincode": 140507
#     }
# }

# data.append(student)

# with open("student.json", "w") as f:
#     json.dump(data, f, indent=4)

# print("Student added!")




import requests
from bs4 import BeautifulSoup 


# param ={}
# def googlereq():
#     url = "https://www.google.com/search"
#     param = 'intitle:"index of" "*.phtml" site:.edu'
#     try:
        
#         req = requests.get(url,params=param)

#         if req.status_code == 200:
#             return req.text

#         data = req.json()
#         print(data)
#     except Exception as e:
#         print(e)
def googlereq(query):
    url = "https://www.google.com/search"
    params = {"q": query}

    try:
        req = requests.get(url, params=params, timeout=10)
        req.raise_for_status()
        return req.text

    except requests.RequestException as e:
        print(e)
        return None



def extract_urls(html):
    soup = BeautifulSoup(html, "html.parser")
    urls = []
    for a in soup.select("a"):
        urls = a.get("href")
        
    return urls


# html = googlereq('intitle:"index of" "*.phtml" site:.edu')
# urls = extract_urls(html)
# print(urls)

# print( 3 and 2)