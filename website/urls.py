
from django.urls import path,include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.index),
    path('about',views.about),
    path('products',views.product),
    path('services',views.services),
    path('careers',views.careers),
    path('downloads',views.downloads),
    path('contact',views.contact),
    path('savenewsletter',views.savenewsletter),
    path('savefform',views.savesform),
    path('savejob',views.savejob),
    path('careers/<int:id>',views.jobapp),
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
