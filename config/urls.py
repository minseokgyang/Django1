"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from http.client import responses

from django.contrib import admin
from django.urls import path
from django.http import HttpResponse,Http404
from django.shortcuts import render
from bookmark import views
from django.urls import path, include
from todo.views import todo_list, todo_info,todo_create,todo_delete,todo_update
from accounts import views as user_views
from todo.cb_views import TodoListView, TodoCreateView, TodoDetailView, TodoUpdateView, TodoDeleteView
from users import views as user_views
from django.conf import settings
from django.conf.urls.static import static

game_list = [
    {'title': '리그 오브 레전드', 'company':'라이엇 게임즈'},
    {'title': 'FC 온라인', 'company':'넥슨'},
    {'title': '발로란트', 'company':'라이엇 게임즈'},
    {'title': '메이플 스토리', 'company':'넥슨'},
    {'title': '로스트아크', 'company':'스마일게이트'},
]

def index(request):
    return HttpResponse('<h1>hello</h1>')

def book_list(request):
    #
    # book_text = ''
    #
    # for i in range(0, 10):
    #     book_text += f'book {i}<br>'

    return render(request, "book_list.html",{'range': range(0,10)})

def book(request, num):
    return render(request, 'book_detail.html',{'num': num})

def language(request, lang):
    return HttpResponse(f'<h1>{lang}언어 페이지 입니다.</h1>')


def games(request):
    # game_titles = [
    #     f'<a href="/games/{index}/">{game["title"]}</a>'
    #     for index, game in enumerate(game_list)
    # ]
    #
    # response_text = '<br>'.join(game_titles)
    #
    # return HttpResponse(response_text)

    return render(request, 'games.html', {'game_list': game_list})

def game_detail(request, index):
    if index > len(game_list) -1:
        raise Http404

    game = game_list[index]
    context = {'game':game}
    return render(request, 'game.html',context)

def gugu(request, num):

    context = {
        'num': num,
        'results': [num * i for i in range(1,10)]
    }

    return render(request, 'gugu.html', context)


urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', index),
    # path('book_list/', book_list),
    # path('book_list/<int:num>/', book),
    # path('language/<str:lang>/', language),
    # path('games/', games),
    # path('games/<int:index>/', game_detail),
    # path('gugu/<int:num>', gugu),
    path('bookmark/', views.bookmark_list),
    path('bookmark/<int:pk>/', views.bookmark_detail),
    path('todo/', todo_list, name='todo_list'),
    path('todo/create/', todo_create, name='todo_create'),
    path('todo/<int:todo_id>/', todo_info, name='todo_info'),
    path('todo/<int:todo_id>/update/', todo_update, name='todo_update'),
    path('todo/<int:todo_id>/delete/', todo_delete, name='todo_delete'),
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('users/',  include('users.urls')),
    path('cbv/', include('todo.urls')),
    path('summernote/', include('django_summernote.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)