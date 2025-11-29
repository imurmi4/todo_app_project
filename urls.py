from django.urls import path
from .views import TodoListCreateAPIView, TodoRetrieveUpdateDestroyAPIView

urlpatterns = [
    path('', TodoListCreateAPIView.as_view(), name='todo-list-create'),
    path('<int:id>/', TodoRetrieveUpdateDestroyAPIView.as_view(), name='todo-detail'),
]