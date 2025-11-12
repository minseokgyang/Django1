from django.contrib.auth import get_user_model
from django.contrib.auth.models import User
from django.db import models
from PIL import Image, UnidentifiedImageError
from pathlib import Path
from io import BytesIO


class Todo(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    description = models.TextField()
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    is_complete = models.BooleanField(default=False)
    thumbnail = models.ImageField(
        upload_to="todo/thumbnails",
        default="todo/no_image/NO-IMAGE.gif",
        null=True,
        blank=True
    )
    completed_image = models.ImageField(
        upload_to='todo/completed_images',
        null=True,
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.completed_image:
            return super().save(*args, **kwargs)

        image = Image.open(self.completed_image)
        image.thumbnail((100, 100))

        image_path = Path(self.completed_image.name)
        thumbnail_name = image_path.stem
        thumbnail_extension = image_path.suffix
        thumbnail_filename = f'{thumbnail_name}_thumbnail{thumbnail_extension}'

        if thumbnail_extension in ['.jpg', '.jpeg']:
            file_type = 'JPEG'
        elif thumbnail_extension == '.png':
            file_type = 'PNG'
        elif thumbnail_extension == '.gif':
            file_type = 'GIF'
        else:
            return super().save(*args, **kwargs)

        temp_thumb = BytesIO()
        try:
            image.save(temp_thumb, format=file_type)
        except UnidentifiedImageError:
            print("이미지 인식 실패: 올바른 이미지가 아님.")
            return super().save(*args, **kwargs)
        temp_thumb.seek(0)


        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'Todo'
        verbose_name_plural = 'Todos'


class Comment(models.Model):
    todo = models.ForeignKey(Todo, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.user}: {self.message}'
