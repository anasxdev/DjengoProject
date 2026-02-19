"""
URL configuration for anaskhan project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from anaskhan import views
from .views import home,markup_page,js_page,css_page,react_page,form_page,post_form
 
 


urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', views.homePage),
    # path('about-us/',views.aboutUS),
    # path('course',views.course),
    # path('course/<int:courseid>',views.courseDetails),
     path('', home, name='home'),
     path('markup/', markup_page, name='markup'),
     path('css/', css_page, name='css'),
     path('js/',js_page,name="js" ),
     path('about/', views.about),
     path('react/', react_page , name="react"),
     path('form/',form_page, name="form"),
     path('post_form/', post_form, name="post_form")

]
