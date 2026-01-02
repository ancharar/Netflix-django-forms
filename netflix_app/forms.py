from django import forms

from .models import (
    Title, Country, Genre, Actor, Director,
    TitleGenre, TitleActor, TitleDirector
)


class TitleForm(forms.ModelForm):
    genres = forms.ModelMultipleChoiceField(
        queryset=Genre.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple
    )
    actors = forms.ModelMultipleChoiceField(
        queryset=Actor.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple
    )
    directors = forms.ModelMultipleChoiceField(
        queryset=Director.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple
    )

    class Meta:
        model = Title
        fields = [
            "name", "type", "release_year",
            "duration", "rating", "date_added",
            "country",
            "genres", "actors", "directors",
        ]
        widgets = {
            "date_added": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Чтобы при редактировании уже выбранные связи были отмечены
        if self.instance and self.instance.pk:
            self.fields["genres"].initial = Genre.objects.filter(
                titlegenre__title=self.instance
            )
            self.fields["actors"].initial = Actor.objects.filter(
                titleactor__title=self.instance
            )
            self.fields["directors"].initial = Director.objects.filter(
                titledirector__title=self.instance
            )

    def save(self, commit=True):
        title = super().save(commit=commit)

        # Если commit=False (редкий случай), связи пока не трогаем
        if not commit:
            return title

        # 1) Очистить старые связи
        TitleGenre.objects.filter(title=title).delete()
        TitleActor.objects.filter(title=title).delete()
        TitleDirector.objects.filter(title=title).delete()

        # 2) Создать новые связи
        TitleGenre.objects.bulk_create([
            TitleGenre(title=title, genre=g)
            for g in self.cleaned_data["genres"]
        ])
        TitleActor.objects.bulk_create([
            TitleActor(title=title, actor=a)
            for a in self.cleaned_data["actors"]
        ])
        TitleDirector.objects.bulk_create([
            TitleDirector(title=title, director=d)
            for d in self.cleaned_data["directors"]
        ])

        return title
