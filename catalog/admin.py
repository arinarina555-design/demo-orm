from django.contrib import admin

from catalog.models import Author, Genre, Book, Publisher


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
   list_display = ("name", "city", "website")
   search_fields = ("name", "city")


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "published_year",
        "price",
        "is_available",
        "publisher",
    )
    list_filter = ("is_available", "genres", "published_year", "publisher")
    search_fields = ("title", "author__name", "publisher__name")
    filter_horizontal = ("genres",)
    list_select_related = ("author","publisher")

