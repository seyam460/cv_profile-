
from django.db import models

class CV(models.Model):
    # Personal Info
    full_name   = models.CharField(max_length=100)
    email       = models.EmailField()
    phone       = models.CharField(max_length=20)
    address     = models.CharField(max_length=200)
    linkedin    = models.URLField(blank=True)
    photo       = models.ImageField(upload_to='photos/', blank=True, null=True)

    # Objective
    objective = models.TextField(blank=True)

    # Skills
    skills = models.TextField(help_text="Comma দিয়ে আলাদা করো, যেমন: Python, Django, SQL")

    # Template
    TEMPLATE_CHOICES = [
        ('1', 'Classic'),
        ('2', 'Modern'),
        ('3', 'Creative'),
    ]
    template = models.CharField(max_length=1, choices=TEMPLATE_CHOICES, default='1')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name

    def skills_list(self):
        return [s.strip() for s in self.skills.split(',')]


class Education(models.Model):
    cv          = models.ForeignKey(CV, on_delete=models.CASCADE, related_name='educations')
    degree      = models.CharField(max_length=100)
    institution = models.CharField(max_length=200)
    year        = models.CharField(max_length=20)
    result      = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Experience(models.Model):
    cv          = models.ForeignKey(CV, on_delete=models.CASCADE, related_name='experiences')
    position    = models.CharField(max_length=100)
    company     = models.CharField(max_length=200)
    duration    = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.position} - {self.company}"
    



