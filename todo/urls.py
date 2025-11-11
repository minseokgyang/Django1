from django.urls import path
from todo.cd_view import TodoListView, TodoCreateView, TodoDetailView, TodoUpdateView, TodoDeleteView , CommentsDeleteView, CommentsUpdateView, CommentsCreateView


urlpatterns = [
    path('todo/', TodoListView.as_view(), name='cbv_todo_list',),
    path('todo/create/', TodoCreateView.as_view(), name='cbv_todo_create'),
    path('todo/<int:pk>/', TodoDetailView.as_view(), name='cbv_todo_info'),
    path('todo/<int:pk>/update/', TodoUpdateView.as_view(), name='cbv_todo_update'),
    path('todo/<int:pk>/delete/', TodoDeleteView.as_view(), name='cbv_todo_delete'),
    path('comment/<int:todo_id>/create/',  CommentsCreateView.as_view(), name='comment_create'),
    path('comment/<int:pk>/delete/',  CommentsDeleteView.as_view(), name='comment_delete'),
    path('comment/<int:pk>/update/', CommentsUpdateView.as_view(), name='comment_update')

]