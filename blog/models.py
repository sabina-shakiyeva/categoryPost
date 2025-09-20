from django.urls import reverse
from django.db import models
from django.utils.text import slugify



class Category(models.Model):
    title = models.CharField(max_length=120,unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering=['title']
        indexes=[models.Index(fields=['title'])]

    def __str__(self):
        return self.title
    def get_absolute_url(self):
        return reverse('blog:post_list')+f'?cat={self.pk}'



class Post(models.Model):
    title=models.CharField(max_length=200)
    slug=models.SlugField(max_length=220,unique=True,blank=True)
    content=models.TextField()
    author=models.CharField(max_length=100,default="anonymous")
    category=models.ForeignKey(Category,on_delete=models.PROTECT,related_name='posts')
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
        ordering=['-created_at'] #default siralama : yeniler uste
        indexes=[
            models.Index(fields=['slug']),
            models.Index(fields=['-created_at']),
            models.Index(fields=['category'])
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        # slug boshdursa avtomatik yarat
        if not self.slug:
            base=slugify(self.title)[:200]
            slug=base
            i=1
            while Post.objects.filter(slug=slug).exists():
                i+=1
                slug=f"{base}-{str(i)}"
            self.slug=slug
        super().save(*args, **kwargs)
    def get_absolute_url(self):
        return reverse('blog:post_detail',kwargs={'slug':self.slug})