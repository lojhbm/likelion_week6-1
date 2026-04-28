from django.db import models
from django.contrib.auth.models import User

# class SetLog(models.Model):
#     game_id = models.CharField(max_length=200)  # CSV의 game_id
#     inning = models.IntegerField()

#     content = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)

#     author = models.ForeignKey(User, on_delete=models.CASCADE)

#     def __str__(self):
#         return f"{self.game_id} - {self.inning}회"
    

class SetLog(models.Model):
    game_id = models.CharField(max_length=100)
    inning = models.IntegerField()
    content = models.TextField()
    photo =  models.ImageField(verbose_name="이미지", blank=True, null=True, upload_to='setlog_photo')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.game_id} - {self.inning}회"