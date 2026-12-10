from django.db import models

from module.models import Module

from accounts.models import User

class Task(models.Model):

    title = models.CharField(max_length=200,null=True)

    description = models.TextField(null=True,blank=True)

    module = models.ForeignKey(Module,on_delete=models.CASCADE)

    file = models.FileField(
        upload_to="task_files/",
        null=True,
        blank=True
    )

    created_by = models.ForeignKey(User,on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"{self.module}-{self.title}"
    