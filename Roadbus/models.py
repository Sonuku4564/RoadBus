from django.db import models

# Create your models here.
class Bus(models.Model):
    origin = models.CharField(max_length=20)
    destination = models.CharField(max_length=20)
    departuretime = models.DateTimeField()
    price = models.IntegerField()

    def __str__(self):
        return f"{self.origin} {self.destination} {self.departuretime} {self.price}"
  
class Booking(models.Model):
    username = models.CharField(max_length = 50)
    email = models.CharField(max_length = 50)
    origin = models.CharField(max_length=20)
    destination = models.CharField(max_length=20)
    date = models.DateTimeField()

    

    def __str__(self):
        return f"{self.username} {self.email} {self.origin} {self.destination}{self.date} "

      
class Feedback(models.Model):
      username = models.CharField(max_length = 50)
      email = models.CharField(max_length = 50)
      feedback = models.TextField(max_length = 200)

      def __str__(self):
        return f"{self.username} {self.email}  {self.feedback} "


