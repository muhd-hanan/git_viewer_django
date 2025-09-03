from django.shortcuts import render
from django.http import JsonResponse
import requests

def index(request):
    return render(request, "index.html")


def get_profile(request):
    username = request.GET.get("username")
    if not username:
        return JsonResponse({"error": "No username provided"}, status=400)

    try:
        # Fetch user data
        user_res = requests.get(f"https://api.github.com/users/{username}")
        if user_res.status_code != 200:
            return JsonResponse({"error": "User not found"}, status=404)

        user_data = user_res.json()

        # Fetch repos
        repos_res = requests.get(
            f"https://api.github.com/users/{username}/repos?sort=updated&per_page=5"
        )
        repos_data = repos_res.json()

        data = {
            "avatar_url": user_data.get("avatar_url"),
            "login": user_data.get("login"),
            "bio": user_data.get("bio"),
            "html_url": user_data.get("html_url"),
            "public_repos": user_data.get("public_repos"),
            "followers": user_data.get("followers"),
            "following": user_data.get("following"),
            "repos": [{"name": r["name"], "url": r["html_url"]} for r in repos_data],
        }
        return JsonResponse(data)

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
