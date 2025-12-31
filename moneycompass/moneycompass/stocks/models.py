from django.db import models

# Create your models here.
class News(models.Model):
    title = models.CharField(max_length=255)
    link = models.URLField()
    description = models.TextField()
    pub_date = models.DateTimeField()

    def __str__(self):
        return self.title