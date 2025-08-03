from django.contrib import admin
from .models import Quote, Reaction


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ('id', 'author', 'short_text', 'created_at')
    search_fields = ('author', 'text')
    list_filter = ('created_at',)

    def short_text(self, obj):
        return obj.text[:50] + ('...' if len(obj.text) > 50 else '')
    short_text.short_description = 'Text preview'


@admin.register(Reaction)
class ReactionAdmin(admin.ModelAdmin):
    list_display = ('id', 'quote', 'emoji', 'created_at')
    list_filter = ('emoji', 'created_at')
    search_fields = ('emoji', 'quote__text')