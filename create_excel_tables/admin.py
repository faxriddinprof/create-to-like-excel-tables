# create_excel_tables/admin.py
from django import forms
from django.contrib import admin

from .models import Spreadsheet
from .widgets import HandsontableWidget


class SpreadsheetAdminForm(forms.ModelForm):
    class Meta:
        model = Spreadsheet
        fields = "__all__"
        widgets = {
            "data": HandsontableWidget,  # Use custom widget for data field
            "columns": forms.HiddenInput,  # Hide columns field, managed by Handsontable
            "name": forms.TextInput(
                attrs={"style": "width: 50%; padding: 8px;"}
            ),  # Style name field
        }

    def clean_data(self):
        """Validate data field to ensure it's a valid JSON array of arrays."""
        data = self.cleaned_data.get("data")
        if not isinstance(data, list) or not all(isinstance(row, list) for row in data):
            raise forms.ValidationError("Data must be a JSON array of arrays.")
        return data

    def clean_columns(self):
        """Validate columns field to ensure it's a valid JSON list of dicts."""
        columns = self.cleaned_data.get("columns")
        if not isinstance(columns, list) or not all(
            isinstance(col, dict) and "id" in col and "title" in col for col in columns
        ):
            raise forms.ValidationError(
                "Columns must be a JSON list of objects with 'id' and 'title' keys."
            )
        return columns


@admin.register(Spreadsheet)
class SpreadsheetAdmin(admin.ModelAdmin):
    form = SpreadsheetAdminForm
    list_display = ("name", "created", "updated", "row_count", "column_count")
    list_filter = ("created", "updated")
    search_fields = ("name",)
    readonly_fields = ("created", "updated")
    fieldsets = (
        (
            None,
            {
                "fields": ("name", "data", "columns"),
                "description": '<div class="help">Use the grid below to edit spreadsheet data. Right-click for context menu, use buttons to add rows/columns, and enter formulas (e.g., =A1+B1).</div>',
            },
        ),
        ("Metadata", {"fields": ("created", "updated"), "classes": ("collapse",)}),
    )

    def row_count(self, obj):
        """Display number of rows in the data field."""
        return len(obj.data) if obj.data else 0

    row_count.short_description = "Rows"

    def column_count(self, obj):
        """Display number of columns in the columns field."""
        return len(obj.columns) if obj.columns else 0

    column_count.short_description = "Columns"

    def get_form(self, request, obj=None, **kwargs):
        """Customize form initialization to pre-populate empty data/columns."""
        form = super().get_form(request, obj, **kwargs)
        if not obj:
            form.base_fields["data"].initial = [[]]  # Default empty grid
            form.base_fields["columns"].initial = [
                {"id": f"C{i+1}", "title": col_index_to_letter(i), "formula": None}
                for i in range(5)  # Default 5 columns (A-E)
            ]
        return form


def col_index_to_letter(index):
    """Convert column index to letter (e.g., 0 -> A, 1 -> B)."""
    letter = ""
    num = index + 1
    while num > 0:
        rem = (num - 1) % 26
        letter = chr(65 + rem) + letter
        num = (num - 1) // 26
    return letter
