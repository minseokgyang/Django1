from django.db import models

# Create your models here.

# Model은 DB테이블
# Field는 DB컬럼

class Bookmark(models.Model):
    name = models.CharField('이름',max_length=100)
    url = models.URLField('URL')
    create_at = models.DateTimeField('생성일시',auto_now_add=True)
    update_at = models.DateTimeField('수정일시',auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '북마크'
        verbose_name_plural = '북마크 목록'

#makemigrations => migration.py 파일을 만듬
# 실제 DB에는 영향 없음, 실제 DB에 넣기위한 정의를 하는 파일을 생성

# migrate -> migartions/ 폴더 안에 있는 migration 파일들을 실제 DB에 적용됨.

# makemigrations 는 깃의 commit과 비슷함 => github엔 적용안하지만 적용할 파일을 만듬
# migrate => 깃의 push와 비슷함 => github엔 적용 로컬에는 커밋 기록 => 디비엔 적용됨.