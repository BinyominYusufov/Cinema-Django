from django.shortcuts import render
from .models import Movie,Perfomance


def home_view(request):
    movie_list = Movie.objects.all()
    perfomance_list = Perfomance.objects.all()
    return render(request,'index.html',{'movies':movie_list,'perfomances':perfomance_list})


def movie_detail_view(request, pk): 
        movie = Movie.objects.filter(id=pk).first()
        perfomances = Perfomance.objects.filter(movie = movie)
        return render(request,'movie_detail_view.html',{'movie':movie,'perfomances':perfomances})


def about(request):
      return render(request,'about.html')


def contact(request):
      return render(request,'contact.html')