from django.contrib import admin
from .models import Profile, Project, Skill, Experience, Certification, ContactMessage
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display=("name","headline","email")
    def has_add_permission(self,request): return not Profile.objects.exists()
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display=("title","category","featured","published","created_at")
    list_filter=("category","featured","published")
    search_fields=("title","summary","description","technologies")
    list_editable=("featured","published")
@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin): list_display=("name","group","level")
@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin): list_display=("role","organization","period")
@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin): list_display=("title","issuer","year")
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display=("name","email","subject","created_at","read")
    readonly_fields=("name","email","subject","message","created_at")
