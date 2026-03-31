"""
URL configuration for music project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from main import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('genres', views.genre),
    path('', views.main),
    path('add_genre/', views.add_genre),
    path('editgenre/<int:id_genre>', views.edit_genre),
    path('deletegenre/<int:id_genre>', views.delete_genre),
    path('tracks', views.tracks),
    path('addtracks/', views.addtracks),
    path('editracks/<int:id_track>', views.editracks),
    path('deltracks/<int:id_track>', views.deltracks),
    path('artists/', views.artists),
    path('add_artist/', views.add_artist),
    path('editartist/<int:id_artist>', views.edit_artist),
    path('deleteartist/<int:id_artist>', views.delete_artist),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
