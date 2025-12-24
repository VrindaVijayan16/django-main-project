from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Employee(models.Model):
    empid = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    salary = models.IntegerField()

    department = models.ForeignKey(
        Department,
        related_name='employees',
        on_delete=models.CASCADE
    )

    photo = models.ImageField(
        upload_to='employees/',
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name
