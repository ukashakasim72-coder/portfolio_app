from django.db import models
from django.utils.text import slugify

class Profile(models.Model):
    name=models.CharField(max_length=120,default="Your Name")
    headline=models.CharField(
        max_length=320,
        default="Python Backend Developer | Django | PostgreSQL | REST API | FastAPI | Flask | Git & GitHub | Deployment on 7 Servers | DSA & Algorithm | C++ | JavaScript | Biomedical Engineer"
    )
    intro=models.TextField(blank=True)
    biography=models.TextField(blank=True)
    email=models.EmailField(blank=True)
    location=models.CharField(max_length=120,blank=True)
    photo=models.ImageField(upload_to="profile/",blank=True,null=True)
    cv=models.FileField(upload_to="cv/",blank=True,null=True)
    github_url=models.URLField(blank=True)
    linkedin_url=models.URLField(blank=True)
    def __str__(self): return self.name

class Project(models.Model):
    CATEGORIES=[("backend","Backend Development"),("biomedical","Biomedical Engineering"),("iot","IoT & Embedded"),("ai","AI & Data"),("web","Web Development"),("other","Other")]
    title=models.CharField(max_length=180)
    slug=models.SlugField(max_length=200,unique=True,blank=True)
    category=models.CharField(max_length=30,choices=CATEGORIES,default="backend")
    summary=models.CharField(max_length=260)
    description=models.TextField()
    cover=models.ImageField(upload_to="projects/",blank=True,null=True)
    technologies=models.CharField(max_length=400,help_text="Separate technologies with commas")
    github_url=models.URLField(blank=True)
    live_url=models.URLField(blank=True)
    video_url=models.URLField(blank=True)
    featured=models.BooleanField(default=False)
    published=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def save(self,*args,**kwargs):
        if not self.slug:
            base=slugify(self.title) or "project"
            candidate=base
            n=2
            while Project.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate=f"{base}-{n}"; n+=1
            self.slug=candidate
        super().save(*args,**kwargs)
    class Meta: ordering=["-featured","-created_at"]
    def __str__(self): return self.title

class Skill(models.Model):
    name=models.CharField(max_length=100)
    group=models.CharField(max_length=100,default="Development")
    level=models.PositiveSmallIntegerField(default=80)
    def __str__(self): return self.name

class Experience(models.Model):
    role=models.CharField(max_length=160)
    organization=models.CharField(max_length=160)
    period=models.CharField(max_length=100,blank=True)
    description=models.TextField(blank=True)
    def __str__(self): return f"{self.role} — {self.organization}"

class Certification(models.Model):
    title=models.CharField(max_length=180)
    issuer=models.CharField(max_length=160,blank=True)
    year=models.CharField(max_length=50,blank=True)
    url=models.URLField(blank=True)
    def __str__(self): return self.title

class ContactMessage(models.Model):
    name=models.CharField(max_length=120)
    email=models.EmailField()
    subject=models.CharField(max_length=180,blank=True)
    message=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    read=models.BooleanField(default=False)
    def __str__(self): return f"{self.name} — {self.subject}"

