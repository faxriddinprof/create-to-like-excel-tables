# create_excel_tables/views.py
from django.views.generic import TemplateView
from rest_framework import viewsets

from .models import Spreadsheet
from .serializers import SpreadsheetSerializer


class SpreadsheetViewSet(viewsets.ModelViewSet):
    queryset = Spreadsheet.objects.all().order_by("-updated")
    serializer_class = SpreadsheetSerializer


# TemplateView to render the Handsontable editor page
class SpreadsheetEditorView(TemplateView):
    template_name = "spreadsheet_list.html"
