from django.shortcuts import redirect, render
from django.http import HttpResponseRedirect, HttpResponse
from .models import Genre, Tracks, Artist
from .forms import ArtistForm, GenreForm, tracksform
# Create your views here.

def main(req):
    return render(req, 'index.html')

def genre(req):
    genres = Genre.objects.all()
    return render(req, 'genres.html', {'genres': genres})

def tracks (request):
    track = Tracks.objects.all()
    return render (request, 'tracks.html', {'tracks': track})

def add_genre(request):
    if request.method == "POST":
        genre = GenreForm(request.POST)
        if genre.is_valid():
            genre.save()
        return HttpResponseRedirect ('/genres')
    else:
        genreForm = GenreForm()
        return render(request, "add_genre.html", {'form': genreForm})

def edit_genre(request, id_genre):
    g = Genre.objects.get(id=id_genre)

    if request.method == "POST":
        genre = GenreForm(request.POST, instance=g)
        if genre.is_valid():
            genre.save()
        return HttpResponseRedirect ('/genres')
    else:
        genreForm = GenreForm(instance=g)
        return render(request, "add_genre.html", {'form': genreForm})
    
def delete_genre(request, id_genre):
    genre = Genre.objects.get(id=id_genre)
    genre.delete()
    return HttpResponseRedirect ('/genres')

def deltracks (request, id_track):
    track = Tracks.objects.get(id=id_track)
    track.delete()
    return HttpResponse ('<h1> Песня удалена </h1><br><a href ="/">на главную</a>')

def editracks (request, id_track) :
    t = Tracks.objects.get(id=id_track)
    
    if request.method == "POST":
        track= tracksform(request.POST, instance = t)
        if track.is_valid():
            track.save()
        return HttpResponseRedirect ('/tracks')
    else:
        tform = tracksform(instance = t)
        return render (request, "add_tracks.html", {'form': tform } )
    
def addtracks (request) :
    if request.method == "POST":
        track = tracksform(request.POST, request.FILES)
        if track.is_valid():
            track.save()
        return HttpResponseRedirect ('/tracks')
    else:
        tform = tracksform()
        return render (request, "add_tracks.html", {'form': tform } )
    
def artists(request):
    a = Artist.objects.all()
    return render(request, 'artists.html', {'artists': a})

def add_artist(request):
    if request.method == "POST":
        artist = ArtistForm(request.POST, request.FILES)
        if artist.is_valid():
            artist.save()
        return redirect('/artists')
    else:
        form = ArtistForm()
        return render(request, "add_artist.html", {'form': form})


def edit_artist(request, id_artist):
    a = Artist.objects.get(id=id_artist)
    if request.method == "POST":
        artist = ArtistForm(request.POST, request.FILES, instance=a)
        if artist.is_valid():
            artist.save()
        return redirect('/artists')
    else:
        form = ArtistForm(instance=a)
        return render(request, "add_artist.html", {'form': form})
    
def delete_artist(request, id_artist):
    a = Artist.objects.get(id=id_artist)
    a.delete()
    return redirect('/artists')