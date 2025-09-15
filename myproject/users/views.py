import requests
from django.shortcuts import render

API_URL = "https://randomuser.me/api/?results=10&seed=abc"


def user_list(request):
    response = requests.get(API_URL)
    data = response.json()
    users = data['results']
    return render(request, 'users/user_list.html', {'users': users})


def user_detail(request, uuid):
    response = requests.get(API_URL)
    data = response.json()
    users = data['results']
    user = next((u for u in users if u['login']['uuid'] == uuid), None)
    return render(request, 'users/user_detail.html', {'user': user})
