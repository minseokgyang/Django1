from django.contrib import admin
from django.contrib.auth.models import User

from todo.models import Todo, Comment

class CommentInline(admin.StackedInline):
    model = Comment
    extra = 0
    fields = ('message','user')

if not admin.site.is_registered(Todo):
    @admin.register(Todo)
    class TodoAdmin(admin.ModelAdmin):
        list_display = ('id','user','title','description','is_complete','start_date','end_date')
        list_filter = ('is_complete',)
        search_fields = ('title',)
        ordering = ('start_date',)
        list_display_links = ('title',)
        fieldsets = (
        ('Todo Info',{
            'fields': ('title','description','is_complete','start_date','end_date')
        }),
        ('Date Range',{
            'fields': ('start_date','end_date')
        }),
        )
        inlines = [CommentInline]

if not admin.site.is_registered(Comment):
    @admin.register(Comment)
    class CommentAdmin(admin.ModelAdmin):
        list_display = ('id','todo','user','message','created_at')
        list_filter = ('todo','user')
        search_fields = ('message','user')
        ordering = ('-created_at',)
        list_display_links = ('message',)
        fieldsets = (
        ('Comment Info',{
            'fields':('todo','user','message')
        }),
        )