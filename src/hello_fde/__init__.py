import httpx

def get_github_profile(username: str) -> dict:
    url = f"https://api.github.com/users/{username}"
    response = httpx.get(url, timeout=10)
    response.raise_for_status()
    return response.json()



def main() -> None:
    profile = get_github_profile("ragibBarket317")
    print(f"Name: {profile['name']}")
    print(f"Public repos: {profile['public_repos']}")