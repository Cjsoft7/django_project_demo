from django.db import models
import uuid
from django.utils.text import slugify
from django.core.exceptions import ValidationError
import os
from django.contrib.auth.models import (
BaseUserManager, AbstractBaseUser, PermissionsMixin
)

# Create your models here.


class UserManager(BaseUserManager):
    def create_user(self, first_name, last_name, email, username, password=None):
   
        if not email:
            raise ValueError('Users must have an email address')
        
        if not username:
            raise ValueError('Users must have an email address')
            
        user = self.model(
            email=self.normalize_email(email),
            username=username,
            first_name=first_name,
            last_name=last_name,  
        )
        
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, first_name, last_name, email, username, password=None):
        user = self.create_user( 
            email=self.normalize_email(email),
            username=username,
            first_name=first_name,
            last_name=last_name,
            password=password,
            ) 
            
        user.is_admin=True
        user.is_staff=True
        user.is_active=True
        user.is_superadmin=True
        user.save(using=self._db)
        return user
    
    
def validateProfilePics(value):
    ext = ('jpg', 'png')
    
    str_value = str(value)
    
    if str_value.endswith(ext):
        return str_value
    else:
        raise ValidationError('Invalid Picture File')
    
    
class User(AbstractBaseUser, PermissionsMixin):
    first_name=models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    username=models.CharField(max_length=50, unique=True)
    email = models.EmailField(max_length=100, unique=True)
    phone_number = models.CharField(max_length=12, blank=True)
    
    #required field
    date_joined = models.DateTimeField(auto_now_add=True) 
    last_login = models.DateTimeField(auto_now_add=True)
    created_date = models.DateTimeField(auto_now_add=True)
    modified_date = models.DateTimeField(auto_now_add=True)
    
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)
    is_superadmin = models.BooleanField(default=False)  
    
    ROLES_CHOICE = [
        ('artist', 'artist'),
        ('normaluser', 'normaluser')
    ]
    
    role = models.CharField(max_length=255, choices=ROLES_CHOICE, default='normaluser')
    
    profile_picture = models.ImageField(upload_to='authuserimage/', blank=True, null=True, validators=[validateProfilePics])
    
    
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']
    
    objects = UserManager()
    
    def __str__(self):
        return self.email
    
    def has_perm(self, perm, obj = None):
        #return super().has_perm(perm, obj)  
        return self.is_admin
    
    def has_module_perms(self, app_label):
        #return super().has_module_perms(app_label)  
        return True
    
    
def validateFile1(value):
    str_value = str(value)
    
    if(str_value.endswith('jpg')):
        return str_value
    
    elif(str_value.endswith('png')):
        return str_value
    
    elif(str_value.endswith('jpeg')):
        return str_value
    
    else:
        raise ValidationError('Invalid Picture File')



def validateOtherFiles(value):
    str_value = str(value)
    
    if(str_value.endswith('mp4')):
        return str_value
    
    elif(str_value.endswith('png')):
        return str_value
    
    elif(str_value.endswith('jpg')):
        return str_value
    
    elif(str_value.endswith('jpeg')):
        return str_value
    
    elif(str_value.endswith('mp3')):
        return str_value
    
    #elif(str_value.endswith('png')):
    #    return str_value
    
    else:
        raise ValidationError('Invalid Picture File')
    
    



class Posts(models.Model):
    slug = models.SlugField(max_length=255, blank=True, null=True)
    title = models.CharField(max_length=255, blank=False, null=False, help_text="Post Title")
    paragraph1 = models.TextField(blank=False, null=False)
    paragraph2 = models.TextField(blank=True, null=True)
    paragraph3 = models.TextField(blank=True, null=True)
    file1 = models.FileField(upload_to='posts/', blank=False, null=False, validators=[validateFile1], help_text="Picture File")
    file2 = models.FileField(upload_to='posts/', blank=True, null=True, validators=[validateOtherFiles], help_text="Picture, Audio and video File")
    file3 = models.FileField(upload_to='posts/', blank=True, null=True, validators=[validateOtherFiles], help_text="Picture, Audio and video File" )
    CATEGORY_CHOICES = [
        ('music', 'music'),
        ('videos', 'videos'),
        ('news', 'news'),
        ('album', 'album'),
        ('beats', 'beats'),
    ]
    category = models.CharField(max_length=255, choices=CATEGORY_CHOICES)
    date_published = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
     
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
        

        
class Comments(models.Model):
    
    body = models.TextField(help_text="Write Your Comment here")
    
    date_time_of_comment = models.DateTimeField(auto_now_add=True)
    
    post = models.ForeignKey(Posts, on_delete=models.CASCADE, related_name='comments', related_query_name='comments', help_text="The posts comment", blank=True, null=True)


class Subscribe(models.Model):
    email = models.EmailField(max_length=255, unique=True)
    
    date_subscribed = models.DateTimeField(auto_now_add=True)
    
    def __str__(self, *args, **kwargs):
        return self.email
    