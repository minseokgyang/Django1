from gc import get_objects

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.http import Http404
from django.shortcuts import get_object_or_404
from bookmark.models import Bookmark
from django.contrib.auth import login as django_login


def bookmark_list(request):
    bookmarks = Bookmark.objects.all()
    context = {'bookmarks': bookmarks}
    return render(request,'bookmark_list.html',context)

def bookmark_detail(request ,pk):
    # try:
    #     bookmark = Bookmark.objects.get(pk=pk)
    # except :
    #     raise Http404

    bookmark = get_object_or_404(Bookmark, pk=pk)

    bookmark = Bookmark.objects.get(pk=pk)
    return render(request, 'bookmark_detail.html', {'bookmark':bookmark})

