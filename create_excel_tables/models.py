from django.db import models


class Spreadsheet(models.Model):
    name = models.CharField(max_length=200)
    # columns: list of {id, title, formula (optional), type}
    columns = models.JSONField(default=list)
    # data: list of rows, each row is list of cell values (Array of Arrays)
    data = models.JSONField(default=list)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
