# urls_admin.py : les routes publiques, avec l'admin en plus.
# Chargé à la place de urls.py là où DJANGO_ADMIN est actif (voir settings.py).
from django.contrib import admin
from django.urls import include, path

from .urls import handler404  # noqa: F401 : Django le cherche dans le fichier de routes chargé

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('myportfolio.urls')),
]
