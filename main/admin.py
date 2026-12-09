from django.contrib import admin

from .models import Testimony, Blog, Comment, Contact


# Register your models here.
@admin.register(Testimony)
class TestimonyAdmin(admin.ModelAdmin):
    list_display =("name", "profession", "created_at")
    search_fields = ("name", "profession")


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display =("title", "author", "created_at")
    search_fields = ("title", "author")
    list_filter = ('author',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display =("name", "email", "blog", "created_at")
    search_fields = ("name", "email", "blog")
    list_filter = ('email',)



@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display =("full_name", "email", "subject", "created_at")
    search_fields = ("full_name", "email")
    list_filter = ('email',)

