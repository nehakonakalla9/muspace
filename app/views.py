from django.shortcuts import render, get_object_or_404
from .models import Profile, Post
from django.views import generic
# Create your views here.

class IndexView(generic.ListView):
    template_name = "app/index.html"
    context_object_name = "profiles"

    def get_queryset(self):
        return Profile.objects.all()


class DetailView(generic.DetailView):
    model = Profile
    template_name = "app/detail.html"
   
    


