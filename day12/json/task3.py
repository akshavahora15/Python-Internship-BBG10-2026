import requests

def get_post_details(post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url)
    return response.json()

result = get_post_details(12)
print(result)