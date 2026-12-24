from django.contrib import admin
from blogs.models import Post
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id','title', 'date_posted','author', 'content']
