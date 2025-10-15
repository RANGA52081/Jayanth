from django.db import models
'''from django.contrib.auth.models import User

class Education(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # <-- causes the 'user_id' column
    degree = models.CharField(max_length=100)
    institution = models.CharField(max_length=150)
    year = models.IntegerField()

    def __str__(self):
        return self.degree
'''