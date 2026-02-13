from django.contrib import admin
from .models import Post


class PostAdmin(admin.ModelAdmin):
    # Columns shown in admin list view
    list_display = ('title', 'content', 'author', 'updated_at', 'created_at')

    # Right-side filters
    list_filter = ('author',)

    # Search bar in admin
    search_fields = ('title', 'content', 'author__username')

    # Ordering (latest first)
    ordering = ('-created_at',)


# Register model with custom admin
admin.site.register(Post, PostAdmin)
