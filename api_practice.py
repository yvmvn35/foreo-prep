import requests

url = "https://api.github.com/users/yvmvn35"
response = requests.get(url)

print(response.status_code)
data = response.json()
print(type(data))
print(data["login"])
print(data["public_repos"])

print(data)
print(data["bio"])
print(data["followers"])
print(data["following"])
print(data["created_at"])
print(data["updated_at"])

print(data.get("abc"))             # None döner, hata vermez
print(data.get("abc", "no value")) # yoksa verdiğin varsayılanı döner
print(data.get("bio", "no value")) # varsa değerini döner

def get_public_repos(username):
    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data.get("public_repos", 0)
    else:
        print(f"Error: {response.status_code}")
        return None

print(get_public_repos("yvmvn35"))
print(get_public_repos("torvalds"))
print(get_public_repos("this-user-does-not-exist-12345"))  # Test with a non-existent user
