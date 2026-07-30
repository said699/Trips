from django.urls import path

from apps.users.views import UpdateUsersView

urlpatterns = [
    path('create/', name='register'),
    path('update/', name='update'),

]