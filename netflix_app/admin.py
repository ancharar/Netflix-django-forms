from django.contrib import admin

from .models import (
    Country, Title, Genre, Actor, Director,
    TitleGenre, TitleActor, TitleDirector
)

admin.site.register(Country)
admin.site.register(Title)
admin.site.register(Genre)
admin.site.register(Actor)
admin.site.register(Director)
admin.site.register(TitleGenre)
admin.site.register(TitleActor)
admin.site.register(TitleDirector)
