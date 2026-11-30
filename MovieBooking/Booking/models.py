from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class MovieDb(models.Model):
    title = models.CharField(max_length=200, unique=True)
    genre = models.CharField(max_length=50)
    language = models.CharField(max_length=50)

    def __str__(self):
        return self.title
    

class ShowDb(models.Model):
    movie = models.ForeignKey(MovieDb,on_delete=models.CASCADE,related_name="shows")
    show_date = models.DateField()
    show_time = models.TimeField()
    # Theatre capacity
    total_seats = models.PositiveIntegerField()
    # Current seats available
    available_seats = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.movie.title} - {self.show_time}"

class BookingDb(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="bookings")
    show = models.ForeignKey(ShowDb, on_delete=models.CASCADE,related_name="bookings")
    seats_booked = models.PositiveIntegerField()
    booked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['user','show'],name="unique_booking")]

    def __str__(self):
        return f"{self.show.movie.title}-{self.show.show_time}-{self.user.username}"

        #   Everything about the customer comes from User, and everything about the movie comes through:
        #   booking.show.movie.title
        #   So you wouldn't even need the separate movie foreign key either.