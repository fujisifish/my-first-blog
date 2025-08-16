from django.urls import path

from . import views

app_name = "polls"
urlpatterns = [
    path('', views.polls_index, name='index'),

    path('book', views.book_detail_query_string, name='book'),
    path('book/<int:book_id>', views.book_detail_path, name='book_detail_path'),
]