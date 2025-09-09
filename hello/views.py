import datetime

from django.http import HttpResponse
from django.shortcuts import render


def index(request):
    return HttpResponse('<body style="background-color:#44444E; display: flex; justify-content: center"><h1 style="color:#D3DAD9; font-size: 6rem">¯\_(ツ)_/¯</h1></body>')


def fancy_index(request):
    return render(request, "hello/index.html")


def hello_name(request, name):
    data = {
        'name': name.capitalize(),
        'time': datetime.datetime.now(),
        'show_time': True
    }
    return render(request, "hello/greet.html", data)
