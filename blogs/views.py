from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect,get_object_or_404
from blogs.models import Post
from django.views.generic import (
ListView,DeleteView,CreateView,UpdateView,DetailView
)

from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin
from django.contrib.auth.models import User
from datetime import date
from django.utils import timezone


class PostListView(ListView):
    model = Post
    context_object_name = 'post_list'
    template_name = 'blogs/home.html'
    paginate_by = 2

class PostDetailView(DetailView):
    model = Post
    content_object_name = 'post'
    template_name = 'blogs/post_detail.html'

class PostCreateView( LoginRequiredMixin,CreateView):
    model = Post
    fields = ['title','content']
    context_object_name = 'form'
    template_name = 'blogs/post_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class PostUpdateView( LoginRequiredMixin,UpdateView):
    model = Post
    fields = ['title','content']
    context_object_name = 'form'
    template_name = 'blogs/post_update.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class UserPostListView(ListView):
    model = Post
    context_object_name = 'user_list'
    template_name = 'blogs/user_list.html'
    paginate_by = 2

    def get_queryset(self):
        username = self.kwargs.get('username')
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            self.user_not_found=True
            self.requested_username=username
            return Post.objects.none()
        return Post.objects.filter(author=user)


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context ["user_not_found"]=getattr(self,"user_not_found", False)
        context ["requested_username"]=getattr(self,"requested_username", None)
        return context



def home_view(request):
    post_list = Post.objects.all()
    context = {
        'post_list': post_list
    }
    return render(request, 'blogs/home.html', context)


def latest_post_view(request):
    latest_post = Post.objects.all().order_by('-date_posted')[0:3]
    context = {
        'latest_post': latest_post
    }
    return render(request, 'blogs/latest_post.html', context)

def today_post_view(request):
    today = timezone.now().date()
    today_post=Post.objects.filter(date_posted=today)
    context = {
        'today_post': today_post
    }
    return render(request, 'blogs/today_post.html', context)

@login_required(login_url='/user/login/')
def about_view(request):
    return render(request, 'blogs/about.html')
