from django.shortcuts import render, HttpResponse



# Create your views here.
def index(request):
    return HttpResponse("Hello, world. You're at the django_website index.")

def polls_index(request):
    return HttpResponse("Hello, world. You're at the polls index.")
def book_detail_query_string(request):
    book_id = request.GET.get('id')
    return HttpResponse(f"您查找的图书ID是：{book_id}")

def book_detail_path(request, book_id):
    return HttpResponse(f"您查找的图书ID是：{book_id}")