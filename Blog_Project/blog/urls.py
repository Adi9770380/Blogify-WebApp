from django.urls import path
from.views import *

urlpatterns = [
    path('',home,name="home"),
    path('about/',about,name="about"),
    path('add_blog/',add_blog,name="add_blog"),
    path('register/',register,name="register"),
    path('login/',login_view,name="login"),
    path('logout/',logout_page,name='logout'),
    path('blog/<slug:slug>/',blog_detail,name='blog_detail'),
    path('delete/<int:id>/', delete_blog, name='delete_blog'),
    path('update/<int:id>/', update_blog,name='update_blog'),
    path('edit_blog/<int:id>/', update_blog, name='edit_blog'),
    
]