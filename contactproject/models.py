from django.db import models

class Contact(models.Model):
    full_name= models.CharField(max_length=120)
    email = models.EmailField(max_length=512)
    phone_number = models.IntegerField(default=+998, max_length=13)
    created_at= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name