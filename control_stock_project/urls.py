
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('stock.urls')),

 #URLS de autenticacion de Django
    path('account/', include('django.contrib.auth.urls'))
]
