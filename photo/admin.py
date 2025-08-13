from django.contrib import admin
from .models import Category, Tag, Album, Photo, Comment, Like

admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Album)
admin.site.register(Photo)
admin.site.register(Comment)
admin.site.register(Like)
