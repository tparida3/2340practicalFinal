from django.urls import path
from . import views

urlpatterns = [
    path("petition/", views.petition_page, name = "petition_page"),
    path("petition/add/", views.add_petition, name = "add_petition"),
    path('petition/<int:petition_id>/vote/', views.vote_petition, name = 'vote_petition'),
    #path('petition/{url 'vote_petition' petition.id %}', views.vote_petition, name = 'vote_petition'),
]