from django.urls import path
from .views import *

app_name = 'apps.users'

urlpatterns = [
    path('register/', RegisterUsersView.as_view(), name='register'),
    path('update/', UpdateUsersView.as_view(), name='update'),
    path('acc-info/', GetUserInfoView.as_view(), name='acc-info'),
    path('login/', LoginUsersView.as_view(), name='login'),
    path('logout/', LogoutUsersView.as_view(), name='logout'),
]