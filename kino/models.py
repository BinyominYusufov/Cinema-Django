from django.db import models


class Movie(models.Model):
    mov_name = models.CharField(max_length=100)
    description = models.TextField(null=True,blank=True)
    duration = models.IntegerField()
    image = models.ImageField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'Movie'
        managed = True

    def __str__(self):
        return self.mov_name
    


class Perfomance(models.Model):
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE)
    per_name = models.CharField(max_length=50)
    data = models.DateTimeField()
    price = models.IntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now=True)

    
    class Meta:
        db_table = 'Perfomance'
        managed = True

    def __str__(self):
        return self.per_name
    