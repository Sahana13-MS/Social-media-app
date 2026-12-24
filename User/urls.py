from django.urls import path
from blogs import views
from django.contrib.auth import views as auth_views
from User import views as user_views
urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='User/login.html'), name='login-page'),
    path('logout/', user_views.logout_view, name='logout-page'),
    path('register/', user_views.register_view, name='register-page'),
    path('profile/', user_views.profile_view, name='profile-page'),

]