from django.db import models
from django.utils import timezone

# Existing Contact model (unchanged)
class Contact(models.Model):
    name = models.CharField(max_length=122)
    email = models.CharField(max_length=122)
    mobile = models.CharField(max_length=12)
    message = models.TextField()
    date = models.DateField()

    def __str__(self):
        return self.name


# 📌 New model to handle image upload, delete and share
class UploadedImage(models.Model):
    image = models.ImageField(upload_to='uploads/')
    title = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title or f"Image {self.pk}"

    def get_filename(self):
        return self.image.name.split('/')[-1]  # For cleaner file name display

    @property
    def image_url(self):
        if self.image and hasattr(self.image, 'url'):
            return self.image.url
        return ""
