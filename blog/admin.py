from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'created_by')
    prepopulated_fields = {'slug':('title',)}
# Register your models here.
