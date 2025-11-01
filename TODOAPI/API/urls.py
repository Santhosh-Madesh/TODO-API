from django.urls import path
from .views import TodoAPIView, TodosAPIView, TodoPendingAPIView, TodoDoneAPIView

urlpatterns = [
    path('todo/', TodoAPIView.as_view(), name='todo'),
    path('todo/<int:pk>/', TodosAPIView.as_view(), name='todos'),
    path('todo/pending/', TodoPendingAPIView.as_view(), name='todo-pending'),
    path('todo/done/', TodoDoneAPIView.as_view(), name='todo-done')
]