"""
URL configuration for MovieBooking project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from Booking import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/',views.UserSignUpView.as_view()),
    path('members/',views.UserListView.as_view()),
    path('movies/',views.MovieListCreateView.as_view()),
    path('movies/<pk>/',views.MovieRetrieveUpdateDeleteView.as_view()),
    path('shows/',views.ShowListCreateView.as_view()),
    path('shows/<pk>/',views.ShowRetrieveUpdateDeleteView.as_view()),
    path('ongoing/',views.ShowListView.as_view()),
    path('ongoing/search/',views.MovieSearchView.as_view()),
    path('booking/',views.BookingListCreateView.as_view()),
    path('booking/<pk>/',views.BookingRetriveUpdateDeleteView.as_view()),
]
