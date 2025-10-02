from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    EmailLoginView,
    TaskListCreateView,
    TaskDetailView,
    UserRegisterView,
    UserDetailView
)

urlpatterns = [
    # Task CRUD
    path('tasks/', TaskListCreateView.as_view(), name='tasks-list-create'),
    path('tasks/<int:pk>/', TaskDetailView.as_view(), name='tasks-detail'),

    # User Authentication
    path('register/', UserRegisterView.as_view(), name='user-register'),
    path('login/', EmailLoginView.as_view(), name='email-login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),

    # User Info
    path('user/', UserDetailView.as_view(), name='user-detail'),
]
