from django.urls import path
from blogs import views

urlpatterns = [
    path('', views.PostListView.as_view(), name='home-page'),
    path('post/<int:pk>/', views.PostDetailView.as_view(), name='detail-page'),
    path('post/create/', views.PostCreateView.as_view(), name='post-create'),
    path('post/int:pk/', views.PostUpdateView.as_view(), name='post-update'),
    path('user/<str:username>/list', views.UserPostListView.as_view(), name='user-post-list'),
    path('latest/post/', views.latest_post_view, name='latest-post'),
    path('today/post/', views.today_post_view, name='today-post'),
    path('about/', views.about_view, name='about-page'),


    #path("", views.home_view, name="home-page"),


]