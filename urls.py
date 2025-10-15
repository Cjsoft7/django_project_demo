from django.urls import path
from . import views


urlpatterns=[
    #path('test/', views.test, name='test'),
    path('home', views.home, name='home'),
    path('cjsoftflix/trending/post/videos', views.videos, name='videos'),
    path('cjsoftflix/trending/post/music', views.music, name='music'),
    path('cjsoftflix/trending/post/news', views.news, name='news'),
    path('cjsoftflix/trending/post/beats', views.beats, name='beats'),
    path('cjsoftflix/trending/post/album', views.album, name='album'),
    path('cjsoftflix/about/us/', views.aboutUs, name='aboutus'),
    path('cjsoftflix/our/services/', views.ourServices, name='ourservices'),
    path('display/posts/content/<slug:slug>', views.displayPost, name='displaypost'),
    path('search/cjsoftflix/website/', views.search, name='search'),
    path('comments', views.commentView, name='comment'),
    path('artistpage', views.artistPageView, name='artistpage'),
    path('normaluserpage', views.normalUserPageView, name='normaluserpage'),
    path('createaccount', views.createAccount, name='createaccount'),
    path('login', views.loginUser, name='login'),
    path('logout', views.logoutView, name='logout'),
    #path('sendemail/', views.sendEmail, name='sendemail'),
    path('sendmail/', views.sendMail, name='sendmail'),
    path('subscribe/', views.subscribe, name='subscribe'),
    path('cjsoftflix/adminpage/', views.adminPage, name='adminpage'),
    #path('upload/chunked/', views.handle_chunked_upload, name='chunked_upload'),
    #path('upload/chunked/complete/', views.handle_chunked_upload_complete, name='chunked_upload_complete'),
    #path('movies/create/', views.create_movie, name='movie_create'),
    # Replace any chunked_upload/chunked_upload_complete references with:
    #path('create_account', views.createAccountView, name='create_account'),
    #path('login', views.loginView, name='login_user'),
   
]