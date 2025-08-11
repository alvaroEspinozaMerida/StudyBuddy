from django.db import models


"""
An app is a Python package that follows Django’s app structure conventions
and is registered in your project’s INSTALLED_APPS so Django knows to include it.
Each app is responsible for one distinct part of the overall project’s functionality.

Key characteristics of an app
	1.	Focused purpose
	•	Example: a blog app (posts), a user management app (accounts), a product catalog app (catalog).
	•	You could theoretically move the app into another Django project and it would still work with minimal changes.

2.	Has its own folder & files
A Django app typically contains:
myapp/
    admin.py        # Admin interface definitions
    apps.py         # App configuration
    models.py       # Database models
    views.py        # View functions or classes
    urls.py         # URL routing for this app
    templates/      # HTML templates for this app
    migrations/     # Database migration files
    
3.	Reusable
	•	Because apps are modular, you can drop an app into a completely different Django project and it will work if its dependencies are met.
	•	This is why there are so many third-party Django apps available.

4.	Independent but connected
	•	Apps interact through Django’s URL routing, signals, or importing each other’s models/views.
	•	The project’s settings.py ties them all together in INSTALLED_APPS.

App vs Project
	•	Project = The whole site. Contains the global configuration (settings.py, urls.py, wsgi.py).
	•	App = A building block of the project. You can have many apps in one project.

Example analogy:

Think of a Django project as a company, and each app as a department with its own responsibilities but working toward the same overall goal.

The models define our data structure, URLs decide which view handles a request, the view queries the database through Django’s ORM,
and the template renders that data into HTML for the browser.



"""

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Note(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='notes')
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.course.title})"