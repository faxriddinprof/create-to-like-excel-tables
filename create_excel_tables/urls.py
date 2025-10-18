# create_excel_tables/urls.py
from django.urls import include, path
from rest_framework import routers

from .views import SpreadsheetEditorView, SpreadsheetViewSet

router = routers.DefaultRouter()
router.register(r"spreadsheets", SpreadsheetViewSet, basename="spreadsheet")

urlpatterns = [
    path("api/", include(router.urls)),  # <-- router URLs qo'shildi
    path(
        "", SpreadsheetEditorView.as_view(), name="editor"
    ),  # root sahifa HTML editor uchun
]
