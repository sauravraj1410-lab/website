from django.contrib import admin
from django.urls import path
from home import views

urlpatterns = [
    # Existing routes (unchanged)
    path('', views.index, name='home'),
    path('base/', views.base, name='base'),
    path('contact/', views.contact, name='contact'),
    path('game/', views.game, name='game'),
    path('story/', views.story, name='story'),
    path('joke/', views.joke, name='joke'),
    path('motivation/', views.motivation, name='motivation'),
    path('telegram/', views.telegram, name='telegram'),
    path('reasoning/', views.reasoning, name='reasoning'),
    path('donate/', views.donation, name='donation'),
   
    # 🆕 New routes for Image Upload / Display / Delete / Share
    path('images/', views.image_gallery, name='image_gallery'),
    path('images/<int:pk>/delete/', views.image_delete, name='image_delete'),
]
