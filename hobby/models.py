from django.db import models


class SpeedwayItem(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    points = models.IntegerField()
    event_date = models.DateField()
    is_favorite = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} ({self.points} pkt)"