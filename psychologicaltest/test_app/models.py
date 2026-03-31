from django.db import models

# Create your models here.
class Userscore(models.Model):
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=[('male', '男'), ('female', '女')], default='male')
    age = models.IntegerField(default=18)
    score = models.IntegerField()
    class Meta:
        db_table = 'userscore'